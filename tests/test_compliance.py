import unittest
from datetime import date

from core.compliance import CheckState, ComplianceCheck, ComplianceRegister


class ComplianceTests(unittest.TestCase):
    def test_pass_requires_evidence(self):
        chk = ComplianceCheck("INS-01", "Insurance audit", date(2027, 1, 10), "ops")
        with self.assertRaises(ValueError):
            chk.complete(CheckState.PASS, "admin", "Looks fine")
        chk.attach("doc://cert-1", "Signed certificate")
        chk.complete(CheckState.PASS, "admin", "Verified")
        self.assertEqual(chk.state, CheckState.PASS)

    def test_register_overdue_and_score(self):
        reg = ComplianceRegister()
        c1 = ComplianceCheck("C1", "Check 1", date(2026, 1, 1), "ops")
        c2 = ComplianceCheck("C2", "Check 2", date(2027, 6, 1), "ops")
        c2.attach("ref", "Evidence")
        c2.complete(CheckState.PASS, "lead", "Approved")
        reg.add(c1)
        reg.add(c2)
        self.assertEqual(reg.overdue(as_of=date(2026, 12, 1)), [c1])
        self.assertEqual(reg.score(), 50.0)
        self.assertEqual(reg.summary()["pass"], 1)


if __name__ == "__main__":
    unittest.main()
