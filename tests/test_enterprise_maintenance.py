import unittest
from datetime import date

from enterprise.maintenance_rules import (
    ServiceInterval,
    WorkOrderStatus,
    estimate_downtime,
    maintenance_cost,
    move_work_order,
    prioritize,
)


class EnterpriseMaintenanceTests(unittest.TestCase):
    def test_work_order_flow_and_intervals(self):
        self.assertEqual(move_work_order(WorkOrderStatus.OPEN, WorkOrderStatus.ASSIGNED), WorkOrderStatus.ASSIGNED)
        interval = ServiceInterval(days=90, kilometres=5000)
        self.assertTrue(interval.due(date(2027, 1, 1), date(2027, 4, 15), 1000, 2000))
        self.assertTrue(interval.due(date(2027, 1, 1), date(2027, 1, 10), 1000, 6500))
        self.assertFalse(interval.due(date(2027, 1, 1), date(2027, 1, 10), 1000, 2000))

    def test_priority_downtime_and_cost(self):
        self.assertEqual(prioritize("high", 5, 4), 69)
        self.assertEqual(estimate_downtime(8, 2, 1), 4.0)
        self.assertEqual(maintenance_cost(2, 500, 1200, 300), 2500.0)


if __name__ == "__main__":
    unittest.main()
