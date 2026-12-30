# 03 — Deterministic Python & Excel Tie-Out (Zero LLM Arithmetic)

> **Rule #3:** LLMs are great at extracting passages and terrible at trusting themselves with arithmetic. Feed raw numbers + EDGAR page citations into **Excel** or **Python** so every ratio, sensitivity, and DCF range is 100% reproducible.

## Files
- **[`AI_Lab_Deterministic_TieOut.xlsx`](AI_Lab_Deterministic_TieOut.xlsx)** — 4-tab live-formula workbook (zero macros, works in Excel & Google Sheets):
  1. `Cell-by-Cell Tie-Out` (raw inputs + EDGAR page citations -> FCF, SBC-adj FCF, `ROIC vs. WACC`, Net Debt/FCF, `12/12` gate)
  2. `Circular Rev & Dep Life` (GPU/server useful-life extension EPS lift + vendor-financing/cloud-credit organic growth adjustment)
  3. `Reverse DCF Ranges` (Bear / Base / Bull probability-weighted two-stage DCF + 75-yr base-rate check)
  4. `Brier & Rejection Log` (logs BOTH buys & passes + live `=(P-O)^2` Brier score)
- **[`deterministic_xray_tieout.py`](deterministic_xray_tieout.py)** — stdlib-only Python CLI (zero pip packages needed!)
- **[`sample_harbor_coffee.json`](sample_harbor_coffee.json)** — fictional practice filing input JSON
- **[`test_deterministic_xray_tieout.py`](test_deterministic_xray_tieout.py)** — unit tests verifying math & red-flag alerts

## Run Locally (Zero Dependencies)
```bash
python3 deterministic_xray_tieout.py sample_harbor_coffee.json
python3 -m unittest -v test_deterministic_xray_tieout.py
```
