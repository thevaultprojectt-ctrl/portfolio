import sqlite3
import unittest
from pathlib import Path

QUERY = (Path(__file__).parent / "reminders.sql").read_text()


class ReminderTest(unittest.TestCase):
    def test_only_due_and_not_reminded(self):
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE appointments (id INTEGER, client TEXT, starts_at TEXT, reminded_at TEXT)")
        db.executemany("INSERT INTO appointments VALUES (?,?,?,?)", [
            (1, "A", "2027-01-05 09:00:00", None),
            (2, "B", "2027-01-05 10:00:00", "2027-01-04 08:00:00"),
            (3, "C", "2027-01-09 10:00:00", None),
        ])
        rows = db.execute(QUERY, {"now": "2027-01-04 12:00:00"}).fetchall()
        self.assertEqual([r[0] for r in rows], [1])


if __name__ == "__main__":
    unittest.main()
