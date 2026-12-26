import json
import unittest
from test_wiki_workflow import Sandbox, ID, DATA, BRIEF

class Integration(unittest.TestCase):
    def setUp(self):
        self.s = Sandbox()
        self.addCleanup(self.s.close)

    def test_limit_before_reservation(self):
        for value in ("0", "6", "xyz"):
            self.s.env["OMA_CONTEXT_WORKERS"] = value
            self.s.oma("research-next", fail=True)
        self.assertFalse(self.s.server.log)

    def test_serial(self):
        self.s.env["OMA_CONTEXT_WORKERS"] = "1"
        self.assertEqual(self.s.start()["data"], DATA)

    def test_one_unicode_line(self):
        brief = "∀ x : ℕ, x ≥ 0\u2028中文\u2029\u0085\u202e\n✓"
        self.s.server.overrides[BRIEF] = (200, brief)
        first = self.s.oma("research-next").splitlines()[0]
        self.assertEqual(json.loads(first)["data"]["brief"], brief)
        self.assertIn("∀", first)
        self.assertNotIn("\u202e", first)

if __name__ == "__main__":
    unittest.main()
