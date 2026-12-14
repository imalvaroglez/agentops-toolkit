import json
from pathlib import Path
import subprocess
import sys
import unittest

from agentops import evaluate

ROOT = Path(__file__).resolve().parent
READY = (ROOT / "examples/ready.json").read_text()


class Gate(unittest.TestCase):
    def check_cli(self, raw, code, decision, reasons):
        proc = subprocess.run([sys.executable, str(ROOT / "agentops.py")],
                              input=raw, capture_output=True, text=True)
        self.assertEqual(proc.returncode, code)
        self.assertEqual(proc.stderr, "")
        self.assertEqual(json.loads(proc.stdout),
                         dict(decision=decision, reasons=reasons))

    def test_examples(self):
        self.check_cli(READY, 0, "ready_for_human_review", [])
        self.check_cli((ROOT / "examples/hold.json").read_text(), 1, "hold",
                       ["self_review", "ci_unsuccessful"])

    def test_each_blocker(self):
        for section, key, value, reason in [
            ("candidate", "status", "closed", "wrong_stage"),
            ("review", "reviewer", "actor-1", "self_review"),
            ("review", "sha", "b"*40, "stale_review"),
            ("review", "verdict", "dismissed", "unapproved"),
            ("ci", "sha", "b"*40, "stale_ci"),
            ("ci", "result", "skipped", "ci_unsuccessful"),
        ]:
            with self.subTest(reason=reason):
                data = json.loads(READY)
                data[section][key] = value
                self.assertEqual(evaluate(data), [reason])

    def test_invalid_input_never_echoed(self):
        for raw in ["", "[]", "{}", READY.replace("actor-2", "Actor-2"),
                    READY.replace("a"*40, "abc"), READY.replace('"success"', 'true'),
                    READY.replace('"ci":', '"ci": {}, "ci":'),
                    READY.replace('"author":', '"extra":"private", "author":')]:
            with self.subTest(raw=raw):
                self.check_cli(raw, 2, "invalid", ["invalid_input"])

    def test_push_and_review_lifecycle(self):
        data = json.loads(READY)
        data["candidate"]["sha"] = "b"*40
        self.assertEqual(evaluate(data), ["stale_review", "stale_ci"])
        data["ci"]["sha"] = "b"*40
        self.assertEqual(evaluate(data), ["stale_review"])
        data["review"]["sha"] = "b"*40
        self.assertEqual(evaluate(data), [])
        for verdict in ("dismissed", "unknown"):
            data["review"]["verdict"] = verdict
            self.assertEqual(evaluate(data), ["unapproved"])
        data["review"]["verdict"] = "approved"
        self.assertEqual(evaluate(data), [])
        del data["ci"]["result"]
        self.check_cli(json.dumps(data), 2, "invalid", ["invalid_input"])
