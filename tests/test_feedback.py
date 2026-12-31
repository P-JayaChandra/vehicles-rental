import unittest

from core.feedback import Review, average_rating


class FeedbackTests(unittest.TestCase):
    def test_average_rating_approved_filter(self):
        reviews = [
            Review(1, 10, 5, "Excellent", approved=True),
            Review(2, 10, 3, "Good", approved=True),
            Review(3, 10, 1, "Pending moderation", approved=False),
        ]
        self.assertEqual(average_rating(reviews, approved_only=True), 4.0)
        self.assertEqual(average_rating(reviews, approved_only=False), 3.0)
        self.assertIsNone(average_rating([], approved_only=True))

    def test_invalid_rating_raises(self):
        with self.assertRaises(ValueError):
            Review(1, 10, 6, "Too high")


if __name__ == "__main__":
    unittest.main()
