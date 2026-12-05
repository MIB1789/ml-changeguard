import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import build_report

class ReportTests(unittest.TestCase):
    def test_report_contains_expected_roles_and_metrics(self):
        report = build_report()
        self.assertEqual(report["status"], "ready_for_review")
        self.assertTrue(report["synthetic"])
        self.assertEqual(report["analyst"]["rows"], 10000)
        self.assertEqual(report["data_engineer"]["mapped_fields"], 8)
        self.assertGreater(report["ml_engineer"]["candidate_roc_auc"], report["ml_engineer"]["baseline_roc_auc"])
        self.assertLess(report["ml_engineer"]["candidate_new_customer_recall"], report["ml_engineer"]["baseline_new_customer_recall"])

    def test_report_calls_are_independent(self):
        first = build_report()
        first["analyst"]["rows"] = 0
        self.assertEqual(build_report()["analyst"]["rows"], 10000)

if __name__ == "__main__":
    unittest.main()
