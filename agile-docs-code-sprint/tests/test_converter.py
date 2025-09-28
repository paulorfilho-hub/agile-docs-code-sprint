import unittest
from decimal import Decimal
from src.converter import CurrencyConverter
from src.rates import StaticRatesProvider


class TestCurrencyConverter(unittest.TestCase):

    def setUp(self):
        # USD=1, BRL=5.10, EUR=0.92
        self.conv = CurrencyConverter(StaticRatesProvider())

    def test_usd_to_brl(self):
        result = self.conv.convert(10, "USD", "BRL")  # 10 * 5.10 = 51.00
        self.assertEqual(result, Decimal("51.00"))

    def test_brl_to_eur(self):
        # 100 BRL -> USD: 100/5.10 = 19.607843..., * 0.92 = 18.038...
        result = self.conv.convert("100", "BRL", "EUR")
        self.assertEqual(result, Decimal("18.04"))

    def test_rounding_half_up(self):
        # Valor que exige arredondamento half-up
        # 1 BRL -> USD: 1/5.10 = 0.19607843..., * 0.92 = 0.180...
        result = self.conv.convert(1, "BRL", "EUR")
        self.assertEqual(result, Decimal("0.18"))

    def test_invalid_currency(self):
        with self.assertRaises(ValueError):
            self.conv.convert(10, "XYZ", "USD")

    def test_negative_value(self):
        with self.assertRaises(ValueError):
            self.conv.convert(-1, "USD", "BRL")


if __name__ == "__main__":
    unittest.main()
