# Mega-Prompt 06 — Adversarial Pre-Mortem, Noise Audit & Personal IC Memory

> **Purpose:** Implements Munger's inversion, Annie Duke's pre-committed kill criteria, Kahneman's **Noise Audit**, and López de Prado / Harvey's **rejection-logging** rule to defeat confirmation bias and *p*-hacking.

---

## Step 1: MANDATORY HUMAN-FIRST GATE (Write BEFORE Opening AI!)
Fill in these 4 lines on paper / Markdown FIRST:
1. My 1-paragraph thesis (why this business beats my passive index hurdle): `________________`
2. My 3 biggest fears / reasons I could lose 50%: `________________`
3. My numeric **Kill Criterion** (exact event that forces an exit/review): `________________`
4. My starting **Probability (%)** that this position beats a global index over 5 years: `____%`

## Step 2: Copy-Paste Red-Team Pre-Mortem Prompt

```text
ROLE: Brutally honest Investment Committee devil's advocate. You are NOT paid to agree with me or make me feel smart.

INPUT: Above is my human-written thesis + attached primary 10-K filing.

EXECUTE 4 ATTACKS:
1. 2030 FAILURE POST-MORTEM: Pretend it is 5 years from today and this stock is DOWN 60%. Write the 3 most plausible, filing-grounded causal paths that killed it (no generic "macro recession" hand-waving — tie each failure to specific margins, debt, customer concentration, pricing, or disruption exposed in the filing).
2. BASE-RATE REALITY CHECK: Identify the implied multi-year growth/margin claim inside my thesis and flag what historical corporate base-rate friction usually breaks streaks like that (mean reversion, new entrants, CapEx bloat, management hubris).
3. SYCOPHANCY & MISSING-EVIDENCE AUDIT: Tell me the 2 strongest facts I completely ignored or glossed over in my thesis above.
4. PRE-COMMITTED KILL TRIGGER REFINEMENT: Propose 2 observable, numeric metrics I can verify once a quarter (no vague vibes) that would prove this thesis is breaking early.
```

## Step 3: Dual-Run NOISE AUDIT (Kahneman Upgrade)
- Open a **brand-new blank chat** with the *exact same prompt* (or run it on a second independent LLM provider).
- Compare Run #1 vs. Run #2 side-by-side:
  - Where do both runs agree? -> High-signal risk worth checking in EDGAR.
  - Where do they flip-flop wildly? -> Low-signal LLM **noise** — discard until verified in primary docs.

## Step 4: Log BOTH Buys AND Rejections!
Record every finished check (even "NO / REJECT") in **`03_Python_Excel_TieOut/AI_Lab_Deterministic_TieOut.xlsx` → `Brier & Rejection Log`** AND save your Markdown card in `05_Red_Line_Policy_and_Memory/personal_ic_memory_template.md`.
