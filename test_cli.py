import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class MenuTests(unittest.TestCase):
    def setUp(self):
        # Work on a fresh copy so a test never reads or replaces local records.
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.script = shutil.copy(Path(__file__).with_name("student_system_v3.py"), self.root)

    def run_menu(self, *answers):
        result = subprocess.run(
            [sys.executable, self.script],
            cwd=self.root,
            input="\n".join(answers) + "\n",
            text=True,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_json_round_trip(self):
        self.run_menu("1", "101", "R101", "2000-01-01", "Demo", "CSE", "City",
                      "demo@example.org", "Python,Maths", "85,95", "90,80", "5", "101", "9")
        report = (self.root / "report_101.txt").read_text(encoding="utf-8")
        self.assertIn("Final Grade: A+", report)
        self.assertIn("Average Attendance: 85.0%", report)
        output = self.run_menu("2", "101", "9")
        self.assertIn("Student Record: Demo", output)
        self.assertIn("Average Marks: 90.0", output)

    def test_mismatched_subjects(self):
        output = self.run_menu("1", "101", "R101", "2000-01-01", "Demo", "CSE", "City",
                               "demo@example.org", "Python,Maths", "85", "90,80", "9")
        self.assertIn("equal length", output)


if __name__ == "__main__":
    unittest.main()
