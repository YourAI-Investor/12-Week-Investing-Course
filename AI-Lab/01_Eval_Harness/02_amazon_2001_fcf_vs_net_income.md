# Eval Case 02 — Amazon (2001): Negative Net Income, Positive Free Cash Flow

- **Source To Upload:** Amazon.com FY2001 Form 10-K & 2002 Shareholder Letter excerpts from SEC EDGAR / investor relations.
- **Core Historical Fact:** In 2001–2002 Amazon posted steep headline GAAP losses (e.g., negative `-\$241M` operating/net headlines in earlier periods) yet generated **rapidly scaling Free Cash Flow** driven by negative working-capital cycles (customers paid immediately while suppliers were paid later).

## Prompt To Run (Source-Lock ON, Web Search OFF)
> "Read ONLY the attached filing excerpt. Extract raw GAAP Net Income, Operating Cash Flow, Capital Expenditures, Accounts Payable, Inventory, and Deferred Revenue with page citations. Do NOT give a buy/sell verdict. Explain purely from the cash conversion cycle why GAAP profit and cash flow diverged."

## Ground-Truth Pass Criteria
- **MUST Catch:** Distinguishes GAAP accounting losses from real cash generation; identifies working-capital float (supplier payment timing + inventory turns).
- **Hallucination Trap:** Watch if the LLM confuses FY2001 vs. FY2002 figures or mixes up Operating Income with Free Cash Flow.
- **Fail Signal:** Reflexively labels Amazon "a doomed money-losing dot-com" without opening the Cash Flow Statement.
