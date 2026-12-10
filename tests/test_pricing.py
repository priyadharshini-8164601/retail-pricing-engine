import unittest
from pricing import calculate_final_price, calculate_loyalty_price


class PricingTests(unittest.TestCase):

    def test_regular_discount_calculation(self):
        self.assertEqual(calculate_final_price(100, 10), 90.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_final_price(100, 0), 100.0)

    def test_full_discount(self):
        self.assertEqual(calculate_final_price(100, 100), 0.0)

    def test_loyalty_discount_for_five_years(self):
        self.assertEqual(calculate_loyalty_price(1000, 5), 800.0)

    def test_loyalty_discount_below_five_years(self):
        self.assertEqual(calculate_loyalty_price(1000, 2), 950.0)


if __name__ == "__main__":
    unittest.main()