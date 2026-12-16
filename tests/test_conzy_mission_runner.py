import tempfile
import unittest
from pathlib import Path

from runtime.conzy_mission_runner import (
    DuplicateMissionError, MissionExecutionError, MissionError,
    MissionRunner, verify_ledger,
)


def actions():
    return {
        "uppercase": lambda data, deps: {"value": data["value"].upper()},
        "join": lambda data, deps: {
            "value": data["prefix"] + deps["first"]["value"]
        },
        "fail": lambda data, deps: (_ for _ in ()).throw(RuntimeError("boom")),
    }


class MissionRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ledger = Path(self.tmp.name) / "receipts.jsonl"
        self.runner = MissionRunner(self.ledger, actions())

    def test_runs_allowlisted_dependency_chain_and_seals_receipts(self):
        result = self.runner.run({
            "mission_id": "mission-001",
            "steps": [
                {"id": "first", "action": "uppercase", "input": {"value": "phoenix"}},
                {"id": "second", "action": "join", "input": {"prefix": "CONZY:"},
                 "depends_on": ["first"]},
            ],
        })
        self.assertEqual(result["outputs"]["second"]["value"], "CONZY:PHOENIX")
        self.assertEqual(result["ledger"]["event_count"], 2)
        self.assertTrue(verify_ledger(self.ledger)["valid"])

    def test_rejects_unregistered_action_before_execution(self):
        with self.assertRaisesRegex(MissionError, "not allowlisted"):
            self.runner.run({"mission_id": "m", "steps": [
                {"id": "x", "action": "shell", "input": {}}
            ]})
        self.assertFalse(self.ledger.exists())

    def test_rejects_forward_or_missing_dependency(self):
        with self.assertRaisesRegex(MissionError, "earlier steps"):
            self.runner.run({"mission_id": "m", "steps": [
                {"id": "x", "action": "join", "input": {}, "depends_on": ["later"]}
            ]})

    def test_rejects_duplicate_mission_id(self):
        mission = {"mission_id": "same", "steps": [
            {"id": "x", "action": "uppercase", "input": {"value": "a"}}
        ]}
        self.runner.run(mission)
        with self.assertRaises(DuplicateMissionError):
            self.runner.run(mission)
        self.assertEqual(verify_ledger(self.ledger)["event_count"], 1)

    def test_failure_is_preserved_and_mission_cannot_replay(self):
        with self.assertRaises(MissionExecutionError):
            self.runner.run({"mission_id": "failed", "steps": [
                {"id": "x", "action": "fail", "input": {}}
            ]})
        self.assertTrue(verify_ledger(self.ledger)["valid"])
        self.assertEqual(verify_ledger(self.ledger)["event_count"], 1)
        with self.assertRaises(DuplicateMissionError):
            self.runner.run({"mission_id": "failed", "steps": [
                {"id": "x", "action": "uppercase", "input": {"value": "retry"}}
            ]})

    def test_detects_tampering(self):
        self.runner.run({"mission_id": "m", "steps": [
            {"id": "x", "action": "uppercase", "input": {"value": "a"}}
        ]})
        self.ledger.write_text(self.ledger.read_text().replace("succeeded", "forged"))
        self.assertFalse(verify_ledger(self.ledger)["valid"])

    def test_refuses_external_change_after_initialization(self):
        self.ledger.write_text("")
        # Recreate a runner so the empty file is the observed baseline.
        runner = MissionRunner(self.ledger, actions())
        with self.ledger.open("a") as stream:
            stream.write("{}\n")
        with self.assertRaisesRegex(MissionError, "changed outside"):
            runner.run({"mission_id": "m", "steps": [
                {"id": "x", "action": "uppercase", "input": {"value": "a"}}
            ]})

    def test_refuses_corrupt_ledger_on_startup(self):
        self.ledger.write_text("{bad json}\n")
        with self.assertRaisesRegex(MissionError, "invalid receipt ledger"):
            MissionRunner(self.ledger, actions())


if __name__ == "__main__":
    unittest.main()
