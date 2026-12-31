"""Run with: python3 -m unittest discover test"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from verify_evidence import check, references  # noqa: E402

NIGHT_DRIVE = "BSpost17juillet.png"  # P066


class VerifyEvidence(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.case = Path(self.tmp.name) / "case"
        shutil.copytree(ROOT, self.case, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.capture = self.case / "evidence" / "captures" / NIGHT_DRIVE

    def problems(self):
        return check(self.case)[0]

    def test_the_real_case_file_is_consistent(self):
        problems, counts = check(ROOT)
        self.assertEqual(problems, [])
        self.assertEqual((counts["captures"], counts["entries"]), (111, 113))

    def test_one_changed_byte_is_detected(self):
        data = bytearray(self.capture.read_bytes())
        data[-1] ^= 1
        self.capture.write_bytes(data)
        self.assertEqual(self.problems(), [f"P066: {NIGHT_DRIVE} was changed (SHA-256 differs)"])

    def test_a_missing_capture_is_detected(self):
        self.capture.unlink()
        self.assertIn(f"P066: {NIGHT_DRIVE} is missing", self.problems())

    def test_an_unlisted_capture_is_detected(self):
        shutil.copy(self.capture, self.capture.with_name("extra.png"))
        self.assertEqual(self.problems(), ["extra.png is not listed in the index"])

    def test_a_reference_to_nothing_is_detected(self):
        report = self.case / "report" / "report.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nSee J999.\n", encoding="utf-8")
        self.assertEqual(self.problems(), ["report/report.md: J999 does not exist"])

    def test_ranges_are_expanded(self):
        self.assertEqual(list(references("J10–12, P066–067")),
                         [("J", 10), ("J", 11), ("J", 12), ("P", 66), ("P", 67)])


if __name__ == "__main__":
    unittest.main()
