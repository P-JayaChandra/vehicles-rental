import tempfile
import unittest
from pathlib import Path

from core.backup import backup_sqlite, mysql_dump_command


class BackupTests(unittest.TestCase):
    def test_backup_sqlite_copies_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "source.db"
            dst = Path(tmp) / "backups" / "copy.db"
            src.write_bytes(b"sqlite-data")
            out = backup_sqlite(src, dst)
            self.assertEqual(out, dst)
            self.assertEqual(dst.read_bytes(), b"sqlite-data")

    def test_backup_sqlite_missing_file_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                backup_sqlite(Path(tmp) / "missing.db", Path(tmp) / "out.db")

    def test_mysql_dump_command_format(self):
        cmd = mysql_dump_command("localhost", "root", "vehicle_rental", "dump.sql")
        self.assertEqual(
            cmd,
            ["mysqldump", "--host", "localhost", "--user", "root", "--result-file", "dump.sql", "vehicle_rental"],
        )


if __name__ == "__main__":
    unittest.main()
