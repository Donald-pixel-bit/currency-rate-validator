import unittest
from validator import validate_transfer

class TestCurrencyValidator(unittest.TestCase):
    def test_valid_usd_transfer(self):
        result = validate_transfer(125.5, "USD")
        self.assertTrue(result["valid"])
        self.assertEqual(result["amount"], 125.50)

    def test_unsupported_currency(self):
        result = validate_transfer(50, "XYZ")
        self.assertFalse(result["valid"])

    def test_negative_amount(self):
        result = validate_transfer(-10, "NGN")
        self.assertFalse(result["valid"])

if __name__ == "__main__":
    unittest.main()
