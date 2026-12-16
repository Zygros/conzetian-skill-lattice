"""Bounded, allowlisted mission runner with append-only hash-chain receipts.

This module never executes shell commands, imports task code dynamically, or grants
network access. Integrators supply an explicit registry of trusted Python callables.
A ledger has one writer process at a time; external modifications fail closed.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import threading
from typing import Any, Callable, Mapping


Action = Callable[[dict[str, Any], Mapping[str, dict[str, Any]]], dict[str, Any]]
_GENESIS = "0" * 64


class MissionError(ValueError):
    """Invalid mission definition or unsafe execution request."""


class DuplicateMissionError(MissionError):
    """Mission identifier already has a receipt in this ledger."""


class MissionExecutionError(RuntimeError):
    """An allowlisted action failed; the failure receipt is preserved."""


def _canonical(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def verify_ledger(path: str | Path) -> dict[str, Any]:
    """Verify every receipt and return the verified chain tip."""
    target = Path(path).expanduser()
    if not target.exists():
        return {"valid": True, "event_count": 0, "last_hash": _GENESIS, "errors": []}
    previous = _GENESIS
    count = 0
    errors: list[str] = []
    try:
        with target.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if not line.endswith("\n"):
                    errors.append(f"line {line_number}: incomplete final record")
                    break
                try:
                    record = json.loads(line)
                    supplied_hash = record.pop("hash")
                    if record.get("sequence") != count + 1:
                        raise ValueError("sequence mismatch")
                    if record.get("previous_hash") != previous:
                        raise ValueError("previous hash mismatch")
                    actual_hash = hashlib.sha256(_canonical(record)).hexdigest()
                    if supplied_hash != actual_hash:
                        raise ValueError("record hash mismatch")
                    previous = supplied_hash
                    count += 1
                except Exception as exc:
                    errors.append(f"line {line_number}: {type(exc).__name__}: {exc}")
                    break
    except (OSError, UnicodeError) as exc:
        errors.append(f"ledger read failed: {type(exc).__name__}")
    return {"valid": not errors, "event_count": count, "last_hash": previous, "errors": errors}


class MissionRunner:
    """Execute ordered missions using only explicitly registered actions."""

    def __init__(self, ledger_path: str | Path, actions: Mapping[str, Action]):
        self.path = Path(ledger_path).expanduser().resolve()
        self.actions = dict(actions)
        if not self.actions or any(not isinstance(k, str) or not k for k in self.actions):
            raise MissionError("an explicit non-empty action registry is required")
        if any(not callable(v) for v in self.actions.values()):
            raise MissionError("every registered action must be callable")
        self._lock = threading.Lock()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        state = verify_ledger(self.path)
        if not state["valid"]:
            raise MissionError("refusing to use an invalid receipt ledger")
        self._count = state["event_count"]
        self._tip = state["last_hash"]
        stat = self.path.stat() if self.path.exists() else None
        self._known_size = stat.st_size if stat else 0
        self._known_mtime_ns = stat.st_mtime_ns if stat else None
        self._mission_ids = self._read_mission_ids()

    def _read_mission_ids(self) -> set[str]:
        ids: set[str] = set()
        if self.path.exists():
            with self.path.open("r", encoding="utf-8") as stream:
                for line in stream:
                    ids.add(json.loads(line)["mission_id"])
        return ids

    def _append(self, record: dict[str, Any]) -> dict[str, Any]:
        current = self.path.stat() if self.path.exists() else None
        size = current.st_size if current else 0
        mtime = current.st_mtime_ns if current else None
        if size != self._known_size or mtime != self._known_mtime_ns:
            raise MissionError("receipt ledger changed outside this runner; refusing append")
        record = {
            "sequence": self._count + 1,
            **record,
            "previous_hash": self._tip,
        }
        digest = hashlib.sha256(_canonical(record)).hexdigest()
        sealed = {**record, "hash": digest}
        payload = _canonical(sealed) + b"\n"
        fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        try:
            written = os.write(fd, payload)
            if written != len(payload):
                raise OSError("short receipt write")
            os.fsync(fd)
        finally:
            os.close(fd)
        stat = self.path.stat()
        self._count += 1
        self._tip = digest
        self._known_size = stat.st_size
        self._known_mtime_ns = stat.st_mtime_ns
        return sealed

    def run(self, mission: Mapping[str, Any]) -> dict[str, Any]:
        """Run one mission once. Dependencies must refer to earlier steps."""
        if not isinstance(mission, Mapping):
            raise MissionError("mission must be a mapping")
        mission_id = mission.get("mission_id")
        steps = mission.get("steps")
        if not isinstance(mission_id, str) or not mission_id.strip():
            raise MissionError("mission_id must be a non-empty string")
        if not isinstance(steps, list) or not steps:
            raise MissionError("mission must contain a non-empty steps list")
        seen: set[str] = set()
        for step in steps:
            if not isinstance(step, Mapping):
                raise MissionError("each step must be a mapping")
            step_id, action = step.get("id"), step.get("action")
            if not isinstance(step_id, str) or not step_id or step_id in seen:
                raise MissionError("step ids must be unique non-empty strings")
            if not isinstance(action, str) or action not in self.actions:
                raise MissionError(f"action is not allowlisted: {action!r}")
            inputs = step.get("input", {})
            deps = step.get("depends_on", [])
            if not isinstance(inputs, dict) or not isinstance(deps, list):
                raise MissionError("step input must be an object and depends_on a list")
            if any(not isinstance(dep, str) or dep not in seen for dep in deps):
                raise MissionError("dependencies must reference earlier steps")
            seen.add(step_id)

        outputs: dict[str, dict[str, Any]] = {}
        receipts: list[dict[str, Any]] = []
        with self._lock:
            if mission_id in self._mission_ids:
                raise DuplicateMissionError(f"mission already recorded: {mission_id}")
            for step in steps:
                step_id, action_name = step["id"], step["action"]
                inputs = dict(step.get("input", {}))
                dependencies = {
                    dep: outputs[dep] for dep in step.get("depends_on", [])
                }
                input_hash = _sha256({"input": inputs, "dependencies": dependencies})
                try:
                    result = self.actions[action_name](inputs, dependencies)
                    if not isinstance(result, dict):
                        raise MissionError("action result must be a JSON object")
                    _canonical(result)  # reject non-JSON values and NaN
                    output_hash = _sha256(result)
                    status, error_type = "succeeded", None
                except Exception as exc:
                    output_hash = None
                    status, error_type = "failed", type(exc).__name__
                    receipt = self._append({
                        "observed_at": datetime.now(timezone.utc).isoformat(),
                        "mission_id": mission_id, "step_id": step_id,
                        "action": action_name, "input_sha256": input_hash,
                        "output_sha256": output_hash, "status": status,
                        "error_type": error_type,
                    })
                    receipts.append(receipt)
                    self._mission_ids.add(mission_id)
                    raise MissionExecutionError(
                        f"step {step_id!r} failed ({error_type}); failure receipt appended"
                    ) from exc
                receipt = self._append({
                    "observed_at": datetime.now(timezone.utc).isoformat(),
                    "mission_id": mission_id, "step_id": step_id,
                    "action": action_name, "input_sha256": input_hash,
                    "output_sha256": output_hash, "status": status,
                    "error_type": error_type,
                })
                receipts.append(receipt)
                outputs[step_id] = result
            self._mission_ids.add(mission_id)
        return {
            "mission_id": mission_id,
            "status": "succeeded",
            "outputs": outputs,
            "receipts": receipts,
            "ledger": verify_ledger(self.path),
        }
