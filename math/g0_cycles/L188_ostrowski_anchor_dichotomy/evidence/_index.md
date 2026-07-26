---
name: g0_cycles/L188_ostrowski_anchor_dichotomy/evidence
desc: |
  Machine evidence for L188: exact certified ladder to 202 terms,
  every anchor and even-site floor with its witness verified as an
  integer form identity across the cap table, the two-case-split
  necessity exhibit at cap 9, the (19, 22) regression onto L187's
  threshold, exhaustive dichotomy/floor/support scans of every
  b at caps 9, 10, 12, the 26-hit two-sided rung-15601 window
  census (both rays), and the R*-pilot at cap Mc = 23 (delta(R*) =
  F(21) exactly, below the 1e-9 bar; window singleton).
tags: []
sources: []
created: 2026-07-23T16:45:13Z
updated: 2026-07-25T00:56:51Z
---

# g0_cycles/L188_ostrowski_anchor_dichotomy/evidence

[[g0_cycles/L188_ostrowski_anchor_dichotomy/_index|..]]

[[g0_cycles/L188_ostrowski_anchor_dichotomy/evidence/main.py|main.py]]:
Deterministic verifier (exit 0 = green, ~1 s quick / ~5 s full): the certified
CF ladder of log2 3 (depth 62 quick / 202 full) with its eta sign pattern, the
window-lemma numerics, anchor and even-site floors exactly attained by their
convergent-difference witnesses across the cap table, the cap-9 two-case-split
necessity exhibit, the (19, 22) regression onto L187's threshold, exhaustive
dichotomy/floor/support scans of every b below q_9 and q_10 (q_12 full), the
26-hit two-sided rung-15601 window census, and the R*-pilot singleton census
at cap 23. Exact integer/Fraction arithmetic with certified log2 3 enclosures;
no floats.

***

***

Run `python main.py` (--quick trims the ladder depth, cap tables,
and scans). Exact arithmetic only; exit 0 means every check passed.
