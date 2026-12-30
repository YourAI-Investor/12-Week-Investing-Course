# Mega-Prompt 04 — Role Packs & Industry Vertical Audit Lenses

> **Purpose:** Swap the analyst lens depending on the business type. Using a SaaS checklist on a bank or a P/E ratio on a REIT destroys results!

---

## 1. Role Packs (Red-Team Switching)
- **Forensic Short-Seller Lens:** *"Assume a veteran short-seller just opened a 5% short position using ONLY this 10-K. Extract the 5 sharpest accounting, balance-sheet, customer-churn, or governance paragraphs they would screenshot on slide 1 of their report. Quote verbatim with page numbers."*
- **Rival Competitor CEO Lens:** *"Assume you are this company's sharpest funded competitor with \$500M cash. Using ONLY the attached disclosures, design a 24-month strategy to steal its most profitable customer segment. Where is the moat thinnest?"*
- **Credit / Bondholder Lens:** *"Ignore stock upside completely. Read ONLY for downside survival: debt maturities, covenant headroom, floating-rate exposure, asset liquidation value, and priority claims ahead of common equity."*

## 2. Industry Vertical Extraction Packs (Raw Inputs Only — Zero LLM Math!)

| Vertical | Exact Extra Line Items to Extract (With Page Citations) | Primary Failure Mode to Hunt |
| :--- | :--- | :--- |
| **SaaS / Cloud Software** | Net Revenue Retention (NRR), Remaining Performance Obligations (RPO), Stock-Based Comp (SBC), Sales & Marketing, Gross Margin ex-cloud hosting | SBC masking flat owner cash flow; seat compression from AI agents |
| **AI Infra / Semiconductors** | Customer concentration, Purchase commitments, Server/GPU depreciation useful life, Equity investments in customers, Export-control revenue share | Circular vendor financing; CapEx cliff; Taiwan/geopolitical choke points |
| **Biotech / Healthcare** | Cash runway (unrestricted cash & burn), Patent expiry dates, Phase-3 trial endpoints, Concentration in top 1–2 drugs, FDA warning letters | Patent cliff / single-trial binary wipeout |
| **Banks / Financials** | CET1 capital ratio, Net Interest Margin (NIM), Non-performing loans (NPL), Loan-loss reserve coverage, Uninsured deposit %, HTM unrealized bond losses | Hidden duration loss + credit-cycle loss spike under leverage |
| **REITs / Real Assets** | FFO & AFFO reconciliation, Occupancy %, Weighted avg lease term, Fixed vs. floating debt %, Maturities next 3 yrs, Share issuance history | Using fake GAAP P/E; debt refinancing wall; dilutive equity raises |
| **Retail / Consumer** | Same-store sales (comp traffic vs. ticket), Inventory turns vs. sales growth, Lease obligations, Franchise vs. company-owned unit economics | Margin compression hidden by store openings; inventory glut |
