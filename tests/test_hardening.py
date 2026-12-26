"""Loopback regression suite for the V2 review findings."""
import json
import subprocess
import unittest
from test_wiki_workflow import Sandbox, NEXT, DESK, ID, BRIEF, DATA, POST, PLAN, READS


class Recovery(unittest.TestCase):
    def setUp(self):
        self.s = Sandbox()
        self.addCleanup(self.s.close)

    def test_cursor_survives(self):
        self.s.server.overrides[NEXT] = (200, dict(DESK, lastNote="invalid\ncursor"))
        self.s.start()
        self.assertTrue((self.s.root / ".oma/leases" / ID).is_file())
        self.assertEqual((self.s.root / ".oma/seen" / ID).read_text().strip(), "0")

    def test_own_match(self):
        self.s.env["OMA_PREFLIGHT"] = "1"
        path = "/api/desk/taken?ids=" + ID + "&by=tester"
        self.s.server.overrides[path] = (200, {"taken": {ID: dict(by="Tester", why="pr")}})
        self.assertEqual(self.s.start()["preflight"]["status"], "own_match")

    def test_missing_and_partial(self):
        self.s.server.overrides[READS["problem"]] = (200, {})
        self.s.server.overrides[READS["failures"]] = (200, dict(hasMore=True, items=[]))
        packet = self.s.start()
        self.assertFalse(packet["complete"])
        self.assertIn("problem", packet["errors"])
        del self.s.server.overrides[READS["problem"]]
        packet = json.loads(self.s.oma("research-context", ID))
        self.assertFalse(packet["complete"])
        self.assertEqual(packet["more_pages"], ["failures"])

    def test_refresh(self):
        s = self.s
        s.start()
        s.server.overrides[BRIEF] = (503, {})
        s.server.overrides[READS["problem"]] = (429, {})
        out = json.loads(s.oma("research-context", ID, "--refresh"))
        self.assertFalse(out["brief_current"])
        s.server.overrides.clear()
        during = json.loads(s.oma("research-context", ID))
        self.assertIn("cooldown", during["errors"]["problem"])
        self.assertEqual(sum(r[0] == READS["problem"] for r in s.server.log), 2)
        next((s.root / ".oma/wiki").glob("*/problem.retry")).write_text("0")
        later = json.loads(s.oma("research-context", ID))
        self.assertEqual(later["sources"]["problem"], "network")
        self.assertEqual(later["data"], DATA)

    def test_identity_change(self):
        attempt = self.s.start()["attempt"]
        self.s.register(attempt)
        self.s.env["OMA_MODEL"] = "other"
        self.s.oma("research-context", ID, fail=True)
        self.s.register(attempt, fail=True)
        self.assertEqual(len(self.s.server.log), 6)

    def test_validation_correction(self):
        s = self.s
        attempt = s.start()["attempt"]
        s.server.overrides[POST] = (422, dict(error="invalid"))
        s.register(attempt, fail=True)
        s.server.overrides[POST] = (200, dict(ok=True, warnings=["test-warning"]))
        result = subprocess.run(["bash", "tools/oma.sh", "research-register", ID, attempt],
            env=s.env, cwd=s.root, text=True, capture_output=True, timeout=15,
            input=json.dumps(dict(PLAN, forecast_minutes=22)), check=True)
        self.assertIn("test-warning", result.stderr)
        self.assertEqual(sum(r[0] == POST for r in s.server.log), 2)


if __name__ == "__main__":
    unittest.main()
