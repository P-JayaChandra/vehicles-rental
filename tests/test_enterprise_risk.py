import unittest

from enterprise.risk_scoring import review_required, score_customer, score_vehicle


class EnterpriseRiskTests(unittest.TestCase):
    def test_customer_and_vehicle_risk_scores(self):
        low = score_customer({"late_returns": 0, "accidents": 0})
        self.assertEqual(low["band"], "low")
        high = score_customer({"late_returns": 8, "accidents": 8, "payment_issues": 5})
        self.assertIn(high["band"], {"high", "critical"})
        v_score = score_vehicle(age=4, accident_count=2, maintenance_overdue_days=10, odometer=50000)
        self.assertEqual(v_score, 45.0)
        self.assertTrue(review_required(65, threshold=60))
        self.assertFalse(review_required(40, threshold=60))


if __name__ == "__main__":
    unittest.main()
