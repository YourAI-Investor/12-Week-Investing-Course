# Mega-Prompt 02 — 10-Year `10-K` Language Diff & `DEF 14A` Proxy Audit

> **Purpose:** Automates what Klarman, Swedroe, and veteran forensic analysts do manually: spotting **subtle wording shifts** in Risk Factors / MD&A / Accounting Policies across multiple years, plus auditing insider alignment & executive pay in the `DEF 14A` proxy statement.
>
> **Mandatory Setup:** Upload **both** an older `10-K` (3–10 yrs ago) and the newest `10-K`, plus the latest `DEF 14A` proxy statement. Disable web search.

---

## Part A: Multi-Year `10-K` Diff Prompt

```text
ROLE: Forensic disclosure auditor. Your sole job is to DIFF the attached OLD Form 10-K against the NEW Form 10-K word-for-word.

HARD RULES:
- Cite exact [Year | Section | Page #] for BOTH old and new passages.
- Quote verbatim wording whenever text was added, softened, or quietly deleted.
- Do NOT compute ratios or guess why a change happened — stick to observable textual changes.

REPORT THESE 5 DIFFS:
1. REVENUE RECOGNITION & ACCOUNTING POLICIES: Any changes in useful life of property/servers/equipment, warranty assumptions, capitalization rules, or deferred-revenue timing.
2. DISAPPEARING OR SOFTENED DISCLOSURES: Key KPIs, churn metrics, segment margins, or backlog stats that USED to be reported in the old 10-K and quietly vanished or changed definition.
3. NEW OR ESCALATED RISK FACTORS: Risk phrases that moved from generic boilerplate to specific named threats (e.g., AI commoditization, export controls, litigation, supplier concentration).
4. RELATED-PARTY & OFF-BALANCE-SHEET COMMITMENTS: New equity-for-compute deals, vendor-financing loans, purchase obligations, leases, or SPE guarantees.
5. ONE-TIME CHARGES REPEATING: Restructuring, impairment, or "adjusted EBITDA" add-backs appearing across multiple consecutive filings.
```

## Part B: 5-Minute `DEF 14A` Proxy & Governance Audit Prompt

```text
ROLE: Shareholder governance analyst reviewing ONLY the attached DEF 14A proxy statement.

EXTRACT WITH EXACT PAGE CITATIONS (NO OPINION, NO MATH):
1. Insider Ownership: Beneficial ownership % of CEO, CFO, and Board as a group (excluding unvested options if separately stated).
2. Incentive Pay Metrics: EXACT metrics driving annual bonuses & long-term stock awards (e.g., Adjusted EBITDA / Revenue growth vs. ROIC / FCF per share / TSR).
3. Red-Flag Clauses: Dual-class voting shares, poison pills, pledging of shares as collateral, related-party leases/consulting contracts paid to family members, or repriced stock options.
4. Dilution & Perks: Total annual equity grant pool as disclosed, plus unusual aircraft/security/tax-gross-up perks.
5. 3 Tough Questions a Long-Term Owner Should Ask Management at the Annual Meeting.
```
