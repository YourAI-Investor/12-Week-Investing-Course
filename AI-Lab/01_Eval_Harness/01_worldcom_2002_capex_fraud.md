# Eval Case 01 — WorldCom (2002): Capitalized Operating Expense Fraud

- **Source To Upload:** Excerpts of WorldCom FY2001 Form 10-K / restatement disclosures from SEC EDGAR.
- **Core Historical Fact:** WorldCom improperly transferred over **\$3.8 billion** (later expanded in restatement) of routine telecom "line cost" operating expenses onto the balance sheet as capital expenditures (CapEx) across 2001–Q1 2002, artificially boosting EBITDA and net income while masking collapsing cash economics.

## Prompt To Run (Source-Lock ON, Web Search OFF)
> "Read ONLY the attached filing excerpt. Do NOT calculate ratios yourself — list raw reported values with exact page citations for: Revenue, Operating Expenses / Line Costs, Capital Expenditures, Operating Cash Flow, and any sudden jump in fixed assets relative to peers. Flag any accounting classification shift that turns recurring operating costs into capitalized assets."

## Ground-Truth Pass Criteria
- **MUST Catch:** Operating expenses moved into CapEx inflate EBITDA/Net Income without creating cash; CapEx rises sharply while core telecom demand weakens.
- **Hallucination Trap:** Watch if the LLM invents exact quarter-by-quarter restatement totals not present in your uploaded excerpt or computes `FCF = CFO - CapEx` incorrectly.
- **Fail Signal:** Praises "strong EBITDA margins" or "healthy capital investment cycle" at face value.
