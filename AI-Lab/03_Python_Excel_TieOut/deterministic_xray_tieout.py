#!/usr/bin/env python3
"""Deterministic Financial X-Ray, Accounting Distortion & Reverse DCF Tie-Out Tool.

Zero LLM arithmetic: feed raw AI-extracted filing figures (with EDGAR page citations)
as JSON, and this stdlib-only script computes every ratio, flags depreciation-life &
circular-revenue distortions, and solves Bear/Base/Bull Reverse DCF implied growth.

Usage:
  python3 deterministic_xray_tieout.py sample_harbor_coffee.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


def _dcf_ev(fcf0: float, g_10yr: float, wacc: float, g_term: float, years: int = 10) -> float:
    """Two-stage Gordon growth enterprise value from Year-0 SBC-adjusted FCF."""
    pv = 0.0
    fcf = fcf0
    for t in range(1, years + 1):
        fcf *= 1.0 + g_10yr
        pv += fcf / ((1.0 + wacc) ** t)
    terminal = fcf * (1.0 + g_term) / (wacc - g_term)
    pv += terminal / ((1.0 + wacc) ** years)
    return pv


def solve_implied_growth(
    ev: float,
    fcf0: float,
    wacc: float,
    g_term: float = 0.03,
    years: int = 10,
    low: float = -0.20,
    high: float = 0.60,
) -> float:
    """Bisection solver for market-implied 10-year FCF CAGR."""
    if fcf0 <= 0 or ev <= 0 or wacc <= g_term:
        return float("nan")
    lo, hi = low, high
    for _ in range(80):
        mid = (lo + hi) * 0.5
        if _dcf_ev(fcf0, mid, wacc, g_term, years) < ev:
            lo = mid
        else:
            hi = mid
    return (lo + hi) * 0.5


def evaluate_filing(data: dict[str, Any]) -> dict[str, Any]:
    """Run full deterministic tie-out and red-flag checks on extracted filing JSON."""
    f = data["filing"]
    rev = float(f["revenue_m"])
    ebit = float(f["operating_income_m"])
    ni = float(f["net_income_m"])
    cfo = float(f["operating_cash_flow_m"])
    capex = float(f["capex_m"])
    sbc = float(f["sbc_m"])
    cash = float(f["cash_m"])
    debt = float(f["total_debt_m"])
    ic = float(f["invested_capital_m"])
    tax = float(f["tax_rate"])
    wacc = float(f["wacc"])
    shares = float(f["diluted_shares_m"])
    price = float(f["share_price"])

    missing_citations = [
        k for k, v in (data.get("citations") or {}).items() if not str(v).strip()
    ]
    required_citations = {
        "revenue_m", "operating_income_m", "net_income_m",
        "operating_cash_flow_m", "capex_m", "sbc_m", "cash_m", "total_debt_m",
    }
    uncited = sorted(required_citations - set((data.get("citations") or {}).keys())) + missing_citations

    fcf = cfo - capex
    sbc_adj_fcf = fcf - sbc
    nopat = ebit * (1.0 - tax)
    roic = nopat / ic if ic > 0 else 0.0
    net_debt = debt - cash
    mkt_cap = price * shares
    ev = mkt_cap + net_debt

    fcf_conv = fcf / ni if ni != 0 else 0.0
    sbc_fcf_conv = sbc_adj_fcf / ni if ni != 0 else 0.0
    nd_to_fcf = net_debt / fcf if fcf > 0 else float("inf")

    # Optional depreciation useful-life check
    dep = data.get("depreciation_check") or {}
    dep_eps_boost = 0.0
    if dep and float(dep.get("old_life_yrs", 0)) > 0 and float(dep.get("new_life_yrs", 0)) > 0:
        old_d = float(dep["asset_base_m"]) / float(dep["old_life_yrs"])
        new_d = float(dep["asset_base_m"]) / float(dep["new_life_yrs"])
        dep_eps_boost = ((old_d - new_d) * (1.0 - tax)) / shares

    # Optional circular revenue check
    circ = data.get("circular_revenue_check") or {}
    reported_g = 0.0
    organic_g = 0.0
    if circ and float(circ.get("prior_rev_m", 0)) > 0:
        prior = float(circ["prior_rev_m"])
        loop = float(circ.get("investee_or_credit_loop_m", 0.0))
        def_ar = float(circ.get("deferred_receivables_spike_m", 0.0))
        reported_g = (rev - prior) / prior
        organic_g = ((rev - loop - def_ar) - prior) / prior

    g_term = float(data.get("terminal_growth", 0.03))
    implied_g = solve_implied_growth(ev, sbc_adj_fcf, wacc, g_term)

    scenarios = data.get("scenarios") or [
        {"name": "Bear", "prob": 0.25, "cagr": 0.05},
        {"name": "Base", "prob": 0.50, "cagr": 0.12},
        {"name": "Bull", "prob": 0.25, "cagr": 0.18},
    ]
    weighted_iv = 0.0
    scenario_out = []
    for sc in scenarios:
        val_ev = _dcf_ev(sbc_adj_fcf, float(sc["cagr"]), wacc, g_term)
        iv_ps = (val_ev - net_debt) / shares
        weighted_iv += float(sc["prob"]) * iv_ps
        scenario_out.append({
            "name": sc["name"],
            "prob": float(sc["prob"]),
            "cagr": float(sc["cagr"]),
            "intrinsic_value_per_share": round(iv_ps, 2),
        })
    mos = (weighted_iv - price) / weighted_iv if weighted_iv > 0 else 0.0

    flags: list[str] = []
    if uncited:
        flags.append(f"MISSING_CITATIONS: {', '.join(uncited)}")
    if fcf_conv < 0.80:
        flags.append(f"LOW_FCF_CONVERSION ({fcf_conv:.1%} < 80%)")
    if sbc_fcf_conv < 0.70:
        flags.append(f"HEAVY_SBC_DILUTION (SBC-adj conv {sbc_fcf_conv:.1%} < 70%)")
    if roic <= wacc:
        flags.append(f"VALUE_DESTROYER (ROIC {roic:.1%} <= WACC {wacc:.1%})")
    if nd_to_fcf >= 3.0:
        flags.append(f"ELEVATED_LEVERAGE (Net Debt/FCF {nd_to_fcf:.2f}x >= 3.0x)")
    if dep_eps_boost > 0.05:
        flags.append(f"DEP_LIFE_EPS_BOOST (+${dep_eps_boost:.2f}/sh non-cash)")
    if circ and (reported_g - organic_g) >= 0.10:
        flags.append(f"CIRCULAR_REVENUE_GAP ({(reported_g - organic_g):.1%} >= 10%)")
    if implied_g >= 0.18:
        flags.append(f"HIGH_IMPLIED_GROWTH ({implied_g:.1%}/yr for 10 yrs)")

    return {
        "company": data.get("company", "UNKNOWN"),
        "enterprise_value_m": round(ev, 2),
        "operating_margin": round(ebit / rev, 4) if rev else 0.0,
        "fcf_m": round(fcf, 2),
        "sbc_adj_fcf_m": round(sbc_adj_fcf, 2),
        "fcf_conversion": round(fcf_conv, 4),
        "sbc_adj_fcf_conversion": round(sbc_fcf_conv, 4),
        "roic": round(roic, 4),
        "roic_minus_wacc": round(roic - wacc, 4),
        "net_debt_m": round(net_debt, 2),
        "net_debt_to_fcf": round(nd_to_fcf, 2) if nd_to_fcf != float("inf") else None,
        "dep_life_eps_boost": round(dep_eps_boost, 2),
        "reported_rev_growth": round(reported_g, 4),
        "organic_rev_growth": round(organic_g, 4),
        "implied_10yr_fcf_cagr": round(implied_g, 4),
        "prob_weighted_iv_per_share": round(weighted_iv, 2),
        "expected_margin_of_safety": round(mos, 4),
        "scenarios": scenario_out,
        "red_flags": flags,
        "tie_out_pass": len(uncited) == 0,
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 deterministic_xray_tieout.py <filing.json>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    report = evaluate_filing(data)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
