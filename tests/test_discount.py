import unittest
from discount import apply_discount


class InitialTests(unittest.TestCase):
    def test_normal_discount(self):
        self.assertEqual(apply_discount(200, 10), 180.0)

    def test_zero_percent(self):
        self.assertEqual(apply_discount(59.99, 0), 59.99)

    def test_full_discount(self):
        self.assertEqual(apply_discount(59.99, 100), 0.0)

    def test_above_maximum(self):
        with self.assertRaisesRegex(ValueError, "percent out of range"):
            apply_discount(100, 150)


class ImprovedTests(unittest.TestCase):
    def test_different_percentage(self):
        self.assertEqual(apply_discount(50, 20), 40.0)

    def test_negative_percent(self):
        with self.assertRaisesRegex(ValueError, "percent out of range"):
            apply_discount(100, -1)

    def test_rounding(self):
        self.assertEqual(apply_discount(19.99, 12.5), 17.49)

    def test_just_inside_limits(self):
        self.assertEqual(apply_discount(100, 0.01), 99.99)
        self.assertEqual(apply_discount(100, 99.99), 0.01)

    def test_zero_price(self):
        self.assertEqual(apply_discount(0, 10), 0.0)

    def test_negative_price_current_contract(self):
        self.assertEqual(apply_discount(-100, 10), -90.0)


if __name__ == "__main__":
    unittest.main()
