import unittest
from datetime import date, timedelta
from decimal import Decimal
from core.pricing import calculate_price
from core.availability import RentalWindow, is_available
from core.validators import normalize_email, positive_decimal
from core.security import safe_local_redirect, password_policy
from core.operations import transition_booking
from core.discounts import Coupon, apply_coupon
from core.maintenance import MaintenanceRecord, maintenance_state

class DomainServiceTests(unittest.TestCase):
 def test_price(self):
  p=calculate_price(1000,date(2027,1,1),date(2027,1,4),"Car",10,18)
  self.assertEqual(p.days,3); self.assertEqual(p.base_amount,Decimal("3000.00")); self.assertEqual(p.discount,Decimal("300.00"))
 def test_overlap(self):
  w=RentalWindow(date(2027,1,2),date(2027,1,5),"Confirmed")
  self.assertFalse(is_available(date(2027,1,4),date(2027,1,6),[w]))
  self.assertTrue(is_available(date(2027,1,5),date(2027,1,7),[w]))
 def test_validation(self):
  self.assertEqual(normalize_email(" TEST@EXAMPLE.COM "),"test@example.com")
  self.assertEqual(positive_decimal("125.5"),Decimal("125.50"))
 def test_redirect_security(self):
  self.assertEqual(safe_local_redirect("/my-bookings"),"/my-bookings")
  self.assertIsNone(safe_local_redirect("https://evil.example"))
  self.assertIsNone(safe_local_redirect("//evil.example"))
 def test_booking_transition(self):
  self.assertEqual(transition_booking("Pending","Confirmed"),"Confirmed")
  with self.assertRaises(ValueError): transition_booking("Cancelled","Confirmed")
 def test_coupon(self):
  c=Coupon("SAVE10",Decimal("10"),date(2027,12,31))
  self.assertEqual(apply_coupon(c,Decimal("1000"),date(2027,1,1)),Decimal("100.00"))
 def test_maintenance(self):
  r=MaintenanceRecord(1,"Oil service",date.today()-timedelta(days=1))
  self.assertEqual(maintenance_state(r),"Overdue")

if __name__=="__main__": unittest.main()
