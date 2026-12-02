import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from cloudguard_checklist import evaluate


class CloudGuardTests(unittest.TestCase):
    def test_evaluates_fixture(self):
        checklist = json.loads((Path(__file__).parent / "checklist.json").read_text())
        result = evaluate(checklist)
        self.assertEqual(result["controls"], 4)
        self.assertEqual(result["passes"], 2)
        self.assertEqual(result["fails"], 1)
        self.assertEqual(len(result["gaps"]), 2)

    def test_empty_checklist_has_zero_coverage(self):
        result = evaluate({"controls": []})
        self.assertEqual(result["coverage_percent"], 0.0)


if __name__ == "__main__":
    unittest.main()
