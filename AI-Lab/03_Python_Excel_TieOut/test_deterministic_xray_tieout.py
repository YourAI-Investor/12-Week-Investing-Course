"""Unit tests for deterministic_xray_tieout.py (Zero-Trust AI Lab)."""

from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from deterministic_xray_tieout import evaluate_filing, solve_implied_growth, _dcf_ev

SAMPLE = Path(__file__).parent / "sample_harbor_coffee.json"


class TestDeterministicXRayTieOut(unittest.TestCase):
    def setUp(self) -> None:
        self.data = json.loads(SAMPLE.read_text(encoding="utf-8"))

    def test_harbor_coffee_baseline_tie_out(self) -> None:
        res = evaluate_filing(self.data)
        self.assertTrue(res["tie_out_pass"])
        self.assertAlmostEqual(res["fcf_m"], 52.0, places=2)
        self.assertAlmostEqual(res["sbc_adj_fcf_m"], 40.5, places=2)
        self.assertAlmostEqual(res["fcf_conversion"], 52.0 / 54.0, places=3)
        self.assertAlmostEqual(res["net_debt_m"], 25.0, places=2)
        self.assertAlmostEqual(res["enterprise_value_m"], 1225.0, places=2)
        self.assertEqual(res["dep_life_eps_boost"], 0.0)
        self.assertEqual(len(res["red_flags"]), 0)

    def test_missing_citation_fails_tie_out(self) -> None:
        bad = copy.deepcopy(self.data)
        del bad["citations"]["capex_m"]
        res = evaluate_filing(bad)
        self.assertFalse(res["tie_out_pass"])
        self.assertTrue(any("MISSING_CITATIONS" in f for f in res["red_flags"]))

    def test_depreciation_life_extension_and_circular_revenue_flagged(self) -> None:
        trap = copy.deepcopy(self.data)
        trap["depreciation_check"] = {"asset_base_m": 120.0, "old_life_yrs": 4.0, "new_life_yrs": 6.0}
        trap["circular_revenue_check"] = {
            "prior_rev_m": 300.0,
            "investee_or_credit_loop_m": 50.0,
            "deferred_receivables_spike_m": 15.0,
        }
        res = evaluate_filing(trap)
        self.assertGreater(res["dep_life_eps_boost"], 0.05)
        self.assertTrue(any("DEP_LIFE_EPS_BOOST" in f for f in res["red_flags"]))
        self.assertTrue(any("CIRCULAR_REVENUE_GAP" in f for f in res["red_flags"]))

    def test_implied_growth_bisection_round_trip(self) -> None:
        ev = _dcf_ev(40.5, 0.145, 0.10, 0.03)
        solved = solve_implied_growth(ev, 40.5, 0.10, 0.03)
        self.assertAlmostEqual(solved, 0.145, places=5)


if __name__ == "__main__":
    unittest.main()
