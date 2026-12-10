import unittest
from pricing import (
    calculate_final_price,
    calculate_festive_discount,
    calculate_loyalty_price
)


class PricingTests(unittest.TestCase):

    def test_standard_ten_percent_discount(self):
        self.assertEqual(calculate_final_price(100, 10), 90.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_final_price(100, 0), 100.0)

    def test_full_discount(self):
        self.assertEqual(calculate_final_price(100, 100), 0.0)

    def test_festive_discount_below_2000(self):
        self.assertEqual(calculate_festive_discount(1000), 900.0)

    def test_festive_discount_above_2000(self):
        self.assertEqual(calculate_festive_discount(3000), 2550.0)

    def test_festive_discount_above_5000(self):
        self.assertEqual(calculate_festive_discount(6000), 4800.0)

    def test_loyalty_discount_for_five_years(self):
        self.assertEqual(calculate_loyalty_price(1000, 5), 800.0)

    def test_loyalty_discount_below_five_years(self):
        self.assertEqual(calculate_loyalty_price(1000, 2), 950.0)

    def test_loyalty_discount_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_loyalty_price(-1000, 5)

    def test_loyalty_discount_negative_membership(self):
        with self.assertRaises(ValueError):
            calculate_loyalty_price(1000, -1)


if __name__ == "__main__":
    unittest.main()