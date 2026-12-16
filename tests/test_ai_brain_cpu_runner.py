import json
import sys
import tempfile
import unittest
from pathlib import Path

from skills.ai_brain_cpu.runner import (
    PROTOCOL, RunnerError, build_request, invoke
)


class RunnerContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.adapter = Path(self.temp.name) / "adapter.py"
        self.adapter.write_text(
            "import json,sys\n"
            "r=json.load(sys.stdin)\n"
            "print(json.dumps({'protocol':r['protocol'],'request_id':r['request_id'],"
            "'ok':True,'backend':'test-adapter','capabilities':['health','execute'],"
            "'result':{'completed':True},'receipt':{'source_commit':None}}))\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def request(self):
        return build_request("health", {}, 2, 100, 4096)

    def test_build_request_is_bounded_and_versioned(self):
        req = self.request()
        self.assertEqual(req["protocol"], PROTOCOL)
        self.assertEqual(req["limits"]["max_instructions"], 100)

    def test_rejects_unbounded_limits(self):
        with self.assertRaises(RunnerError):
            build_request("execute", {}, 0, 100, 4096)
        with self.assertRaises(RunnerError):
            build_request("execute", {}, 2, 0, 4096)

    def test_round_trip_to_adapter(self):
        response = invoke([sys.executable, str(self.adapter)], self.request(), 2)
        self.assertEqual(response["backend"], "test-adapter")
        self.assertTrue(response["result"]["completed"])
        self.assertEqual(len(response["receipt"]["input_sha256_expected"]), 64)
        self.assertEqual(len(response["receipt"]["output_sha256_observed"]), 64)

    def test_rejects_wrong_request_id(self):
        self.adapter.write_text(
            "import json\n"
            "r=json.load(__import__('sys').stdin)\n"
            "r['request_id']='wrong'\n"
            "r.update(ok=True,backend='fake',result={},receipt={})\n"
            "print(json.dumps(r))\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(RunnerError, "request_id mismatch"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_malformed_output(self):
        self.adapter.write_text("print('not-json')\n", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "not one valid JSON"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_adapter_failure(self):
        self.adapter.write_text(
            "import json,sys\n"
            "r=json.load(sys.stdin)\n"
            "print(json.dumps({'protocol':r['protocol'],'request_id':r['request_id'],"
            "'ok':False,'error':'intentional test failure'}))\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(RunnerError, "intentional test failure"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)


if __name__ == "__main__":
    unittest.main()
