import unittest
from pricing import calculate_final_price


class PricingTests(unittest.TestCase):

    def test_ten_percent_discount(self):
        self.assertEqual(calculate_final_price(100, 10), 90.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_final_price(100, 0), 100.0)

    def test_full_discount(self):
        self.assertEqual(calculate_final_price(100, 100), 0.0)


if __name__ == "__main__":
    unittest.main()