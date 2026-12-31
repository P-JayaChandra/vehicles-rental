import unittest

from enterprise.analytics_rules import (
    average_daily_rate,
    cancellation_rate,
    growth_rate,
    moving_average,
    percentile,
    revenue_per_vehicle,
    summarize,
    utilization,
)


class EnterpriseAnalyticsTests(unittest.TestCase):
    def test_utilization_and_rates(self):
        self.assertEqual(utilization(15, 20), 75.0)
        self.assertEqual(average_daily_rate(15000, 10), 1500.0)
        self.assertEqual(revenue_per_vehicle(30000, 5), 6000.0)
        self.assertEqual(cancellation_rate(2, 10), 20.0)

    def test_stats_helpers(self):
        self.assertEqual(summarize([10, 20, 30])["mean"], 20.0)
        self.assertEqual(percentile([10, 20, 30, 40], 50), 25.0)
        self.assertEqual(growth_rate(100, 125), 25.0)
        self.assertEqual(moving_average([10, 20, 30, 40], 2), [15.0, 25.0, 35.0])


if __name__ == "__main__":
    unittest.main()
