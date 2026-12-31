import unittest

from core.notifications import NotificationQueue


class NotificationsTests(unittest.TestCase):
    def test_enqueue_unread_and_mark_read(self):
        q = NotificationQueue()
        n1 = q.enqueue("user@example.com", "Confirmed", "Your booking is ready")
        n2 = q.enqueue("other@example.com", "Reminder", "Pickup tomorrow")
        self.assertEqual(q.unread("user@example.com"), [n1])
        q.mark_read(n1)
        self.assertEqual(q.unread("user@example.com"), [])
        self.assertEqual(q.unread("other@example.com"), [n2])


if __name__ == "__main__":
    unittest.main()
