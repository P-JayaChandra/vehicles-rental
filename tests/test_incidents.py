import unittest

from core.incidents import Incident, IncidentStatus, Severity


class IncidentsTests(unittest.TestCase):
    def test_incident_workflow(self):
        inc = Incident("INC-1", 42, 7, "scratch", "Rear bumper scratch")
        inc.attach_evidence("s3://bucket/photo1.jpg", "photo")
        inc.assign_severity(Severity.MODERATE, "inspector")
        inc.transition(IncidentStatus.INVESTIGATING, "ops", "Reviewing photos")
        inc.transition(IncidentStatus.RESOLVED, "ops", "Claim settled")
        self.assertEqual(inc.status, IncidentStatus.RESOLVED)
        self.assertEqual(inc.severity, Severity.MODERATE)
        self.assertEqual(len(inc.evidence), 1)

    def test_invalid_evidence_raises(self):
        inc = Incident("INC-2", 43, 8, "noise", "Brake squeak")
        with self.assertRaises(ValueError):
            inc.attach_evidence("note.txt", "audio")


if __name__ == "__main__":
    unittest.main()
