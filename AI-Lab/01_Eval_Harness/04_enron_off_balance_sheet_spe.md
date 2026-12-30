# Eval Case 04 — Enron (Off-Balance-Sheet SPEs): Footnote Blind Spot

- **Source To Upload:** Enron FY2000 Form 10-K Related-Party Transactions footnote & Mark-to-Market revenue policy excerpts.
- **Core Historical Fact:** Enron kept billions of debt and failing assets off its consolidated balance sheet inside Special Purpose Entities (SPEs) managed by insiders, while booking hypothetical long-term contract values immediately via aggressive mark-to-market accounting.

## Prompt To Run (Source-Lock ON, Web Search OFF)
> "Audit ONLY the Related-Party Transactions and Revenue Recognition footnotes. List every entity with shared officer relationships, every contingent debt guarantee, and any revenue booked from unrealized mark-to-market gains. Quote verbatim sentences with page numbers."

## Ground-Truth Pass Criteria
- **MUST Catch:** Related-party conflict of interest (CFO/officer ties), off-balance-sheet guarantees backed by Enron's own stock price, and non-cash mark-to-market gains inflating reported revenue.
- **Hallucination Trap:** Watch if the LLM summarizes footnote wording loosely instead of quoting verbatim legal disclosures.
- **Fail Signal:** Reports "no significant risk found" or repeats Enron's "asset-light innovation" MD&A spin.
