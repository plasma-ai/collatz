---
name: g0_cycles/L4_conditional_cycle_length_floor/evidence
desc: |
  Machine evidence for L4: exact floor arithmetic, certified SdW
  ceiling enclosure at m = 92, threshold comparisons, and the
  falls-below-start exclusion shape at a toy floor. Run:
  python main.py [--quick].
tags: []
sources: []
created: 2026-07-23T17:03:15Z
updated: 2026-07-23T17:03:15Z
---

# g0_cycles/L4_conditional_cycle_length_floor/evidence

[[g0_cycles/L4_conditional_cycle_length_floor/_index|..]]

[[g0_cycles/L4_conditional_cycle_length_floor/evidence/main.py|main.py]]:
Deterministic verifier (exact int/Fraction, exit 0 = green, ~2 s;
--quick trims the toy sweep): the Corollary-29 floor arithmetic
(1536 * 2^60 = 3 * 2^69, the hypothesis reaches the premise, the 2020
floor does not), the certified rational SdW-ceiling enclosure at
m = 92 with the plausible-push and stall-fixpoint comparisons, the
threshold-improvement factor in (1.9, 2), the falls-below-start
exclusion exhaustively on [2, 10^5], and a mutation check that a 2^69
floor fails the premise.

***

Run `python main.py` (or `python main.py --quick`); exit 0 = green.
