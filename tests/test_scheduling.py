import unittest
from datetime import datetime

from core.scheduling import Roster, Shift


class SchedulingTests(unittest.TestCase):
    def test_assign_workload_and_availability(self):
        roster = Roster()
        s1 = Shift(1, datetime(2027, 1, 1, 9, 0), datetime(2027, 1, 1, 17, 0), branch_id=10)
        s2 = Shift(2, datetime(2027, 1, 1, 14, 0), datetime(2027, 1, 1, 20, 0), branch_id=10)
        roster.assign(s1)
        roster.assign(s2)
        self.assertEqual(roster.workload(1), 8.0)
        self.assertEqual(roster.available_staff(10, datetime(2027, 1, 1, 10, 0)), [2])
        self.assertEqual(len(roster.branch_schedule(10, datetime(2027, 1, 1, 12, 0), datetime(2027, 1, 1, 18, 0))), 2)
        self.assertEqual(roster.remove(1, datetime(2027, 1, 1, 9, 0)), 1)

    def test_overlapping_shift_rejected(self):
        roster = Roster()
        roster.assign(Shift(1, datetime(2027, 1, 1, 9, 0), datetime(2027, 1, 1, 13, 0), branch_id=1))
        with self.assertRaises(ValueError):
            roster.assign(Shift(1, datetime(2027, 1, 1, 12, 0), datetime(2027, 1, 1, 15, 0), branch_id=1))


if __name__ == "__main__":
    unittest.main()
