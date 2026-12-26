"""Desk routing regressions. Temporary local state only."""
from pathlib import Path
import tempfile
import json
import subprocess
import sys
import unittest

helper = Path(__file__).resolve().parents[1] / "tools/lease_files.py"


class Route(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.lease = self.root / ".oma/leases/T"
        self.lease.parent.mkdir(parents=True)

    def invoke(self, **kw):
        data = dict(problem=dict(id="T", kind="step"), lease="fixture", file="proofs/T.lean")
        data.update(kw)
        return subprocess.run([sys.executable, "-I", "-S", str(helper), "route"], cwd=self.root,
                              input=json.dumps(data), text=True, capture_output=True)

    def test_bad_cursor(self):
        for value in ("bad\nvalue", True, -1, {}, "٣"):
            response = self.invoke(lastNote=value)
            self.assertEqual(response.stdout.splitlines()[4], "0")
            self.assertEqual(self.lease.read_text(), "fixture\n")

    def test_bad_route_keeps_lease(self):
        for value in (None, "bad\nfile", "x\x00"):
            response = self.invoke(file=value)
            self.assertNotEqual(response.returncode, 0)
            self.assertIn("lease retained", response.stderr)
            self.assertEqual(self.lease.read_text(), "fixture\n")

    def test_refusal(self):
        self.assertEqual(self.invoke(error="nothing_matches").stdout.splitlines()[0], "nothing_matches")
        self.assertFalse(self.lease.exists())

    def test_good_cursor(self):
        self.assertEqual(self.invoke(lastNote=19).stdout.splitlines(), ["", "T", "proofs/T.lean", "step", "19", "end"])


if __name__ == "__main__":
    unittest.main()
