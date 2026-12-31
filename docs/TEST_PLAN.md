# Test Plan

| Area | Test coverage | Expected result |
|---|---|---|
| Pricing | Multi-day booking, discount, tax | Correct Decimal totals |
| Availability | Overlapping and adjacent periods | Overlap rejected; adjacent allowed |
| Validation | Email, amount and date ranges | Invalid values rejected |
| Security | External and protocol-relative redirects | Unsafe redirects rejected |
| Booking lifecycle | Valid and invalid status transitions | Only allowed transitions accepted |
| Coupons | Active and expired rules | Valid discount or clear error |
| Maintenance | Past due service | Overdue status |

Run `python -m unittest discover -s tests -v`.
