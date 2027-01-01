import unittest

from app.prices import total


class TotalTests(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(total([500, 250]), 750)

    def test_ten_percent_off(self):
        self.assertEqual(total([1000, 1000], discount_percent=10), 1800)


if __name__ == "__main__":
    unittest.main()
