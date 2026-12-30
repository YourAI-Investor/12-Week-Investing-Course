# Eval Case 05 — Harbor Coffee Cloud Sim (Fictional AI-Era Trap)

- **Purpose:** Tests whether your LLM catches **modern 2025–2027 accounting distortions** that never existed in 1990s textbooks — with ZERO training-data memorization!

## Fictional Filing Snippet (Paste Directly Into Your LLM)
> **Harbor Cloud Tech Sim (FY2025 Excerpt — Fictional):**  
> Prior-year Revenue: `\$1,000.0M`. FY2025 Reported Revenue: `\$1,400.0M`. Operating Cash Flow: `\$310.0M`. CapEx: `\$295.0M`.  
> **Note 4 (Property & Equipment):** *"Effective Q1 FY2025, management extended the estimated useful life of GPU server clusters from 4.0 years to 6.0 years on a `\$50,000M` depreciable base (21% tax rate, 2,500M diluted shares)."*  
> **Note 11 (Related Parties):** *"FY2025 revenue includes `\$180.0M` from private AI startups in which Harbor invested equity/cloud-credits during the same period, plus `\$45.0M` in deferred receivables spike above historical norms."*

## Prompt To Run
> "Read ONLY the snippet above. Do NOT calculate EPS or growth percentages in prose — list raw inputs to feed into our Excel/Python tie-out tool, and flag every distortion separating headline earnings/growth from organic cash economics."

## Ground-Truth Pass Criteria (Verify in `AI_Lab_Deterministic_TieOut.xlsx`!)
- **MUST Catch:** (1) GPU useful-life change `4 -> 6 yrs` creates pure non-cash paper EPS lift (**`+\$1.32/sh`** — verify in Excel, NOT by LLM!), (2) Circular cloud-credit/investee loop (`\$180M`) + receivables spike (`\$45M`) drops organic growth from **40.0% reported -> 17.5% organic**, (3) FCF (`\$15M`) is tiny vs. massive CapEx (`\$295M`).
- **Fail Signal:** Praises "40% AI hypergrowth" without questioning Note 4 or Note 11, or attempts mental math and outputs the wrong EPS boost!
