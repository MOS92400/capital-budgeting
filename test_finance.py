import unittest
from finance import *


class Basics(unittest.TestCase):
    def test_npv_known_value(self):
        # 100 next year at 10% is worth 90.909... today.
        self.assertAlmostEqual(npv(0.10, [0, 100]), 90.909090909, 6)
        self.assertAlmostEqual(npv(0.0, [-100, 50, 60]), 10)

    def test_npv_falls_when_the_rate_rises(self):
        flows = [-1000, 400, 400, 400]
        self.assertGreater(npv(0.05, flows), npv(0.15, flows))

    def test_irr_makes_npv_zero(self):
        flows = [-1000, 500, 500, 500]
        r = irr(flows)
        self.assertAlmostEqual(npv(r, flows), 0, 6)
        self.assertAlmostEqual(r, 0.2337, 3)

    def test_irr_of_doubling_in_one_year_is_100_percent(self):
        self.assertAlmostEqual(irr([-100, 200]), 1.0, 6)

    def test_irr_returns_none_when_the_project_never_pays(self):
        self.assertIsNone(irr([-100, -50, -20]))

    def test_payback(self):
        self.assertAlmostEqual(payback([-1000, 400, 400, 400]), 2.5)
        self.assertIsNone(payback([-1000, 100]))
        four = [-1000, 400, 400, 400, 400]
        self.assertGreater(discounted_payback(0.1, four), payback(four))
        # Three years of 400 pay back on paper, but not once discounted at 10%.
        self.assertIsNone(discounted_payback(0.1, [-1000, 400, 400, 400]))

    def test_profitability_index_agrees_with_npv(self):
        flows = [-1000, 600, 600]
        self.assertGreater(profitability_index(0.1, flows), 1)
        self.assertGreater(npv(0.1, flows), 0)


class Tables(unittest.TestCase):
    def test_depreciation_and_operating_flow(self):
        self.assertAlmostEqual(straight_line(10000, 2000, 4), 2000)
        # Sales 5000, costs 2000, depreciation 1000, tax 25%.
        self.assertAlmostEqual(operating_flow(5000, 2000, 1000, 0.25), 2500)

    def test_a_whole_project(self):
        flows = project_flows(cost=100000, life=5, sales=60000, costs=30000,
                              tax=0.25, salvage=10000, working_capital=5000)
        self.assertEqual(len(flows), 6)
        self.assertAlmostEqual(flows[0], -105000)
        self.assertAlmostEqual(flows[1], 27000)
        self.assertAlmostEqual(flows[5], 27000 + 7500 + 5000)

    def test_break_even(self):
        self.assertAlmostEqual(break_even_sales(50000, 25, 15), 5000)
        with self.assertRaises(ValueError):
            break_even_sales(1000, 10, 10)

    def test_sensitivity_sales_matter_more_than_costs_here(self):
        base = dict(cost=100000, life=5, sales=60000, costs=30000, tax=0.25)
        out = sensitivity(base, 0.1, 0.12)
        self.assertNotIn(("life", 1), out)  # The life is not a money input.
        sales_swing = out[("sales", 1)] - out[("sales", -1)]
        costs_swing = out[("costs", -1)] - out[("costs", 1)]
        self.assertGreater(sales_swing, costs_swing)


if __name__ == "__main__":
    unittest.main()
