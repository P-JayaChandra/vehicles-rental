import unittest
from datetime import date

from enterprise.calendar_rules import (
    RentalPeriod,
    business_days,
    due_date,
    late_days,
    month_bounds,
    parse_date,
    split_period,
)


class EnterpriseCalendarTests(unittest.TestCase):
    def test_rental_period_operations(self):
        p = RentalPeriod(date(2027, 1, 1), date(2027, 1, 7))
        self.assertEqual(p.days, 7)
        self.assertTrue(p.contains(date(2027, 1, 4)))
        self.assertEqual(len(list(p.weekdays())), 5)
        self.assertEqual(len(list(p.weekends())), 2)
        self.assertEqual(len(list(split_period(p, 3))), 3)

    def test_date_helpers(self):
        self.assertEqual(parse_date("05/02/2027"), date(2027, 2, 5))
        self.assertEqual(business_days(date(2027, 1, 1), date(2027, 1, 7), holidays=[date(2027, 1, 1)]), 4)
        self.assertEqual(month_bounds(2027, 2), (date(2027, 2, 1), date(2027, 2, 28)))
        self.assertEqual(due_date(date(2027, 1, 1), 3), date(2027, 1, 3))
        self.assertEqual(late_days(date(2027, 1, 3), date(2027, 1, 6)), 3)


if __name__ == "__main__":
    unittest.main()
