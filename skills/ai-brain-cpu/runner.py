#!/usr/bin/env python3
"""Bounded JSON process bridge for the Conzetian AI-Brain CPU adapter."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path
from typing import Any

PROTOCOL = "conzetian.ai-brain-cpu.v1"
DEFAULT_TIMEOUT = 10.0
DEFAULT_MAX_INSTRUCTIONS = 100_000
DEFAULT_MAX_OUTPUT_BYTES = 1_048_576


class RunnerError(RuntimeError):
    pass


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _load_payload(path: str | None) -> Any:
    if not path:
        return {}
    return json.loads(Path(path).read_text(encoding="utf-8"))


def build_request(operation: str, payload: Any, timeout: float,
                  max_instructions: int, max_output_bytes: int) -> dict[str, Any]:
    if operation not in {"health", "execute", "benchmark"}:
        raise RunnerError(f"unsupported operation: {operation}")
    if timeout <= 0 or timeout > 3600:
        raise RunnerError("timeout must be in (0, 3600] seconds")
    if max_instructions < 1 or max_instructions > 1_000_000_000:
        raise RunnerError("max-instructions must be in [1, 1000000000]")
    if max_output_bytes < 128 or max_output_bytes > 64 * 1024 * 1024:
        raise RunnerError("max-output-bytes must be in [128, 67108864]")
    return {
        "protocol": PROTOCOL,
        "request_id": str(uuid.uuid4()),
        "operation": operation,
        "payload": payload,
        "limits": {
            "timeout_seconds": timeout,
            "max_instructions": max_instructions,
            "max_output_bytes": max_output_bytes,
        },
    }


def _safe_environment() -> dict[str, str]:
    # Do not inherit API tokens, cloud credentials, or unrelated secrets.
    allowed = ("PATH", "SYSTEMROOT", "WINDIR", "LANG", "LC_ALL",
               "PYTHONIOENCODING", "PYTHONUTF8")
    return {key: os.environ[key] for key in allowed if key in os.environ}


def invoke(adapter: list[str], request: dict[str, Any], timeout: float) -> dict[str, Any]:
    if not adapter:
        raise RunnerError("adapter command is required")
    if any("\x00" in part for part in adapter):
        raise RunnerError("adapter command contains a NUL byte")
    try:
        env = _safe_environment()
        with tempfile.TemporaryDirectory(prefix="ai-brain-cpu-adapter-") as scratch_home:
            # Avoid inheriting host HOME and its default cloud/provider credential files.
            env.update({
                "HOME": scratch_home,
                "USERPROFILE": scratch_home,
                "TMPDIR": scratch_home,
                "TEMP": scratch_home,
                "TMP": scratch_home,
            })
            proc = subprocess.run(
                adapter,
                input=json.dumps(request, ensure_ascii=False),
                text=True,
                encoding="utf-8",
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=timeout,
                check=False,
                shell=False,
                env=env,
            )
    except subprocess.TimeoutExpired as exc:
        raise RunnerError(f"adapter exceeded {timeout:g}s timeout") from exc
    if proc.returncode != 0:
        detail = proc.stderr.strip()[:2000] or "no stderr supplied"
        raise RunnerError(f"adapter exited {proc.returncode}: {detail}")
    raw = proc.stdout
    if len(raw.encode("utf-8")) > request["limits"]["max_output_bytes"]:
        raise RunnerError("adapter response exceeds max-output-bytes")
    try:
        response = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RunnerError(f"adapter stdout is not one valid JSON object: {exc}") from exc
    if not isinstance(response, dict):
        raise RunnerError("adapter response must be a JSON object")
    if response.get("protocol") != PROTOCOL:
        raise RunnerError("adapter protocol mismatch")
    if response.get("request_id") != request["request_id"]:
        raise RunnerError("adapter request_id mismatch")
    if response.get("ok") is not True:
        raise RunnerError(f"adapter reported failure: {response.get('error') or 'unspecified error'}")
    if not isinstance(response.get("backend"), str) or not response["backend"].strip():
        raise RunnerError("adapter response missing backend name")
    if not isinstance(response.get("result"), dict):
        raise RunnerError("adapter result must be a JSON object")
    capabilities = response.get("capabilities")
    if not isinstance(capabilities, list) or any(not isinstance(item, str) for item in capabilities):
        raise RunnerError("adapter capabilities must be a list of strings")
    if request["operation"] in {"execute", "benchmark"} and response["result"].get("completed") is not True:
        raise RunnerError("adapter did not report a completed execution")
    receipt = response.get("receipt")
    if not isinstance(receipt, dict) or "source_commit" not in receipt:
        raise RunnerError("adapter response missing provenance receipt")
    source_commit = receipt.get("source_commit")
    if source_commit is not None and (
        not isinstance(source_commit, str) or re.fullmatch(r"[0-9a-fA-F]{40,64}", source_commit) is None
    ):
        raise RunnerError("receipt source_commit must be null or a full hexadecimal commit hash")
    input_hash = hashlib.sha256(_canonical(request["payload"])).hexdigest()
    output_hash = hashlib.sha256(_canonical(response["result"])).hexdigest()
    if receipt.get("input_sha256") != input_hash:
        raise RunnerError("receipt input_sha256 does not match the submitted payload")
    if receipt.get("output_sha256") != output_hash:
        raise RunnerError("receipt output_sha256 does not match the returned result")
    receipt["input_sha256_expected"] = input_hash
    receipt["output_sha256_observed"] = output_hash
    return response


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter", required=True,
                        help="adapter executable; use --adapter-arg for fixed arguments")
    parser.add_argument("--adapter-arg", action="append", default=[],
                        help="fixed adapter argument; may be repeated")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument("--max-instructions", type=int, default=DEFAULT_MAX_INSTRUCTIONS)
    parser.add_argument("--max-output-bytes", type=int, default=DEFAULT_MAX_OUTPUT_BYTES)
    parser.add_argument("--payload-file")
    parser.add_argument("operation", choices=("health", "execute", "benchmark"))
    args = parser.parse_args(argv)
    try:
        payload = _load_payload(args.payload_file)
        request = build_request(args.operation, payload, args.timeout,
                                args.max_instructions, args.max_output_bytes)
        response = invoke([args.adapter, *args.adapter_arg], request, args.timeout)
        print(json.dumps(response, indent=2, ensure_ascii=False, sort_keys=True))
        return 0
    except (OSError, ValueError, RunnerError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
