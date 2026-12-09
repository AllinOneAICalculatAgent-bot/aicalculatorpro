import unittest
from calculator import *

class CalculatorTests(unittest.TestCase):
    def test_gst_exclusive(self):
        r = gst_calculate(1000, 18, "exclusive")
        self.assertAlmostEqual(r["gst"], 180)
        self.assertAlmostEqual(r["total"], 1180)

    def test_gst_inclusive(self):
        r = gst_calculate(1180, 18, "inclusive")
        self.assertAlmostEqual(r["base_amount"], 1000)
        self.assertAlmostEqual(r["gst"], 180)

    def test_emi_zero_interest(self):
        self.assertAlmostEqual(emi_calculate(12000, 0, 12)["emi"], 1000)

    def test_emi_standard(self):
        self.assertAlmostEqual(emi_calculate(100000, 12, 12)["emi"], 8884.8789, places=2)

    def test_sip_zero_return(self):
        r = sip_future_value(1000, 0, 12)
        self.assertAlmostEqual(r["estimated_value"], 12000)

    def test_compound(self):
        self.assertAlmostEqual(compound_interest(1000, 10, 2)["final_value"], 1210)

    def test_profit_loss(self):
        r = profit_loss(120, 100)
        self.assertAlmostEqual(r["profit_or_loss"], 20)
        self.assertAlmostEqual(r["margin_percent"], 100/6)

    def test_tds(self):
        r = tds_calculate(10000, 10)
        self.assertAlmostEqual(r["tds"], 1000)
        self.assertAlmostEqual(r["net_payable"], 9000)

    def test_currency(self):
        self.assertAlmostEqual(currency_convert(10, 83), 830)

    def test_loan_zero_interest(self):
        r = loan_eligibility(50000, 5000, 0, 100, 40)
        self.assertAlmostEqual(r["available_emi"], 15000)
        self.assertAlmostEqual(r["estimated_loan"], 1500000)

    def test_export_costing(self):
        r = export_costing(100, 10, 10, 10, 20, 5, 5, 2, 0.01)
        self.assertAlmostEqual(r["total_cost_inr"], 160)
        self.assertAlmostEqual(r["cost_per_unit_inr"], 80)
        self.assertAlmostEqual(r["cost_per_unit_foreign_currency"], 0.8)

    def test_income_tax_custom_slabs(self):
        r = income_tax_estimate(1000000, 200000, 500000, 5, 800000, 10, 20)
        # 300,000*5% + 300,000*10% + 200,000*20% = 85,000
        self.assertAlmostEqual(r["estimated_tax"], 85000)

    def test_invalid_months(self):
        with self.assertRaises(ValueError):
            emi_calculate(10000, 8, 0)

if __name__ == "__main__":
    unittest.main()
