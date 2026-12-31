import unittest
from datetime import datetime

from enterprise.service_quality import (
    escalation_level,
    nps_score,
    resolution_hours,
    response_minutes,
    satisfaction_score,
    sla_met,
)


class EnterpriseServiceQualityTests(unittest.TestCase):
    def test_sla_and_timing(self):
        opened = datetime(2027, 1, 1, 9, 0)
        responded = datetime(2027, 1, 1, 9, 30)
        resolved = datetime(2027, 1, 1, 13, 0)
        self.assertEqual(response_minutes(opened, responded), 30.0)
        self.assertEqual(resolution_hours(opened, resolved), 4.0)
        self.assertTrue(sla_met(opened, resolved, limit_hours=4))
        self.assertEqual(escalation_level(10, "high"), "escalate")

    def test_satisfaction_and_nps(self):
        self.assertEqual(satisfaction_score([5, 4, 3]), 4.0)
        self.assertEqual(nps_score(60, 20, 100), 40.0)


if __name__ == "__main__":
    unittest.main()
