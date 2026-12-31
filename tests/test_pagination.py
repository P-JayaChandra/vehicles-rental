import unittest

from core.pagination import page_args, paginate


class PaginationTests(unittest.TestCase):
    def test_page_args_clamping(self):
        self.assertEqual(page_args("2", "20"), (2, 20))
        self.assertEqual(page_args("-5", "999", default=12, maximum=50), (1, 50))
        self.assertEqual(page_args("bad", "bad", default=10), (1, 10))

    def test_paginate_slice(self):
        items = list(range(1, 26))
        self.assertEqual(paginate(items, 2, 10), list(range(11, 21)))
        self.assertEqual(paginate(items, 3, 10), list(range(21, 26)))


if __name__ == "__main__":
    unittest.main()
