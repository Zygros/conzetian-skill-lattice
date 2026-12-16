import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts.validate_skill_frontmatter import validate_skill_text

RUNNER_PATH = Path(__file__).resolve().parents[1] / "skills" / "ai-brain-cpu" / "runner.py"
SPEC = importlib.util.spec_from_file_location("conzetian_ai_brain_cpu_runner", RUNNER_PATH)
runner = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(runner)
PROTOCOL = runner.PROTOCOL
RunnerError = runner.RunnerError
build_request = runner.build_request
invoke = runner.invoke


class RunnerContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.adapter = Path(self.temp.name) / "adapter.py"
        self.adapter.write_text(
            """\
import json, sys
r = json.load(sys.stdin)
print(json.dumps({
    "protocol": r["protocol"], "request_id": r["request_id"],
    "ok": True, "backend": "test-adapter",
    "capabilities": ["health", "execute"],
    "result": {"completed": True}, "receipt": {"source_commit": None}
}))
""",
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def request(self, max_output_bytes=4096):
        return build_request("health", {}, 2, 100, max_output_bytes)

    def test_skill_frontmatter_and_package_shape(self):
        skill_path = RUNNER_PATH.parent / "SKILL.md"
        skill_text = skill_path.read_text(encoding="utf-8")
        self.assertEqual(validate_skill_text(skill_text, str(skill_path)), [])
        self.assertLess(len(skill_text.splitlines()), 500)
        self.assertEqual(skill_path.parent.name, "ai-brain-cpu")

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
            """\
import json, sys
r = json.load(sys.stdin)
r["request_id"] = "wrong"
r.update(ok=True, backend="fake", result={}, receipt={})
print(json.dumps(r))
""", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "request_id mismatch"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_wrong_protocol(self):
        self.adapter.write_text(
            """\
import json, sys
r = json.load(sys.stdin)
r["protocol"] = "wrong"
r.update(ok=True, backend="fake", result={}, receipt={})
print(json.dumps(r))
""", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "protocol mismatch"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_malformed_output(self):
        self.adapter.write_text("print('not-json')\n", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "not one valid JSON"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_adapter_failure(self):
        self.adapter.write_text(
            """\
import json, sys
r = json.load(sys.stdin)
print(json.dumps({
    "protocol": r["protocol"], "request_id": r["request_id"],
    "ok": False, "error": "intentional test failure"
}))
""", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "intentional test failure"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_rejects_oversized_response(self):
        self.adapter.write_text("print('x' * 256)\n", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "exceeds max-output-bytes"):
            invoke([sys.executable, str(self.adapter)], self.request(128), 2)

    def test_enforces_outer_timeout(self):
        self.adapter.write_text("import time\ntime.sleep(1)\n", encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "exceeded 0.1s timeout"):
            invoke([sys.executable, str(self.adapter)], self.request(), 0.1)

    def test_rejects_nonzero_exit(self):
        self.adapter.write_text(
            "import sys\nprint('adapter fault', file=sys.stderr)\nsys.exit(7)\n",
            encoding="utf-8")
        with self.assertRaisesRegex(RunnerError, "exited 7"):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)

    def test_cli_invokes_interpreter_adapter(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = runner.main([
                "--adapter", sys.executable,
                "--adapter-arg", str(self.adapter),
                "health",
            ])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())["backend"], "test-adapter")

    def test_adapter_does_not_inherit_cloud_secret_variables(self):
        self.adapter.write_text(
            """\
import json, os, sys
r = json.load(sys.stdin)
assert "OPENAI_API_KEY" not in os.environ
print(json.dumps({
    "protocol": r["protocol"], "request_id": r["request_id"],
    "ok": True, "backend": "isolated", "result": {}, "receipt": {}
}))
""", encoding="utf-8")
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "must-not-leak"}):
            invoke([sys.executable, str(self.adapter)], self.request(), 2)


if __name__ == "__main__":
    unittest.main()
