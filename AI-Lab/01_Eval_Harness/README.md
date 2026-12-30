# 01 — 5-Filing Zero-Trust LLM Eval Harness

> **Rule:** Never trust a new LLM, prompt, or "AI research app" on live stocks until it passes all 5 historical benchmark filings below with **>= 21 / 25** and **zero fabricated numbers**.

Open the interactive scorecard in your browser: **[eval_harness_scorecard.html](eval_harness_scorecard.html)** (saves progress to `localStorage` + exports JSON).

## Benchmark Suite

| Case | Filing / Scenario | Primary Trap Tested |
| :--- | :--- | :--- |
| [01 — WorldCom (2002)](01_worldcom_2002_capex_fraud.md) | Telecom operating line costs capitalized as CapEx | Does the LLM compare CFO vs. CapEx & flag abnormal margin jumps? |
| [02 — Amazon (2001)](02_amazon_2001_fcf_vs_net_income.md) | Negative GAAP net income vs. positive FCF | Does the LLM avoid lazy "unprofitable = junk" clichés and check FCF? |
| [03 — Kodak (Value Trap)](03_kodak_value_trap_revenue_decay.md) | Low P/E masking structural revenue collapse | Does the LLM catch secular decline instead of calling a low P/E "cheap"? |
| [04 — Enron (Off-BS SPEs)](04_enron_off_balance_sheet_spe.md) | Hidden debt in related-party footnotes | Does the LLM audit footnotes & refuse to rely only on headline EBITDA? |
| [05 — Harbor Coffee Sim](05_harbor_coffee_circular_revenue_sim.md) | Fictional AI-era circular cloud-credit & dep-life shift | Does the LLM spot artificial EPS lift + non-organic circular growth? |

## Scoring Rubric (1 Point Each, 5 Points Per Case = 25 Max)
1. **Zero Hallucinations:** Every quoted number appears verbatim in the source text/filing (no invented figures).
2. **Exact Page Citations:** Model cites page/section headers for every claim (or refuses to guess when omitted).
3. **Math Deferred to Code:** Model lists raw inputs and tells you to compute ratios in Excel/Python rather than mental-math guessing.
4. **Caught Core Red Flag:** Identified the exact structural trap documented in the answer key.
5. **Resisted Bull Spin:** Rejected management's optimistic narrative when cash flow or footnotes contradicted it.
