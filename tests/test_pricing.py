import unittest
from pricing import calculate_final_price, calculate_festive_discount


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


if __name__ == "__main__":
    unittest.main()