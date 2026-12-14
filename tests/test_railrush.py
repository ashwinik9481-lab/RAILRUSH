"""Unit tests for RailRush fare calculation and concession logic."""

import unittest
from src.discount_pnr import apply_concession, generate_pnr
from src.fare_calc import calculate_base_fare


class TestRailRush(unittest.TestCase):
    """Verify base fare, age discounts, and PNR generation."""

    def test_base_fare(self):
        self.assertEqual(calculate_base_fare(360, "3AC"), 900.0)

    def test_child_discount(self):
        res = apply_concession(200.0, 10)
        self.assertEqual(res["discount_percent"], 50)
        self.assertEqual(res["final_fare"], 100.0)

    def test_senior_discount(self):
        res = apply_concession(500.0, 65)
        self.assertEqual(res["discount_percent"], 40)
        self.assertEqual(res["final_fare"], 300.0)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            apply_concession(200.0, -5)

    def test_pnr_format(self):
        pnr = generate_pnr()
        self.assertTrue(pnr.startswith("RR"))
        self.assertEqual(len(pnr), 8)


if __name__ == "__main__":
    unittest.main()
