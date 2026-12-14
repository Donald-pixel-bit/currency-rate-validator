import unittest
from fee_calculator import calculate_transfer_fee

class TestFeeCalculator(unittest.TestCase):
    def test_standard_tier_fee(self):
        result = calculate_transfer _fee(200, "USD")
        self.assertTrue(result["valid"])
        self.assertEqual(result["fee"], 3.00)
        self.assertEqual(result["total_debit"], 203.00)

if __name__ == "__main__":
    unittest.main()
