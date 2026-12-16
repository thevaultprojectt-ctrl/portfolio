import unittest

from sync import apply_event

EVENT = {"id": "e1", "email": "Ana@Example.com", "name": "Ana Test", "starts_at": "2027-01-05T10:00"}


class SyncTest(unittest.TestCase):
    def test_repeat_is_ignored(self):
        contacts, seen = {}, set()
        self.assertTrue(apply_event(EVENT, contacts, seen))
        self.assertFalse(apply_event(EVENT, contacts, seen))
        self.assertEqual(len(contacts["ana@example.com"]["appointments"]), 1)

    def test_missing_field(self):
        with self.assertRaises(ValueError):
            apply_event({"id": "e2"}, {}, set())


if __name__ == "__main__":
    unittest.main()
