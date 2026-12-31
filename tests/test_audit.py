import json
import tempfile
import unittest
from pathlib import Path

from core.audit import write_event


class AuditTests(unittest.TestCase):
    def test_write_event_appends_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "audit.jsonl"
            rec1 = write_event("login", actor_id=1, entity_type="user", entity_id=1, path=target)
            rec2 = write_event("book", actor_id=1, entity_type="booking", entity_id=9, details={"days": 3}, path=target)
            lines = target.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 2)
            self.assertEqual(json.loads(lines[0])["event"], rec1["event"])
            self.assertEqual(json.loads(lines[1])["details"], rec2["details"])


if __name__ == "__main__":
    unittest.main()
