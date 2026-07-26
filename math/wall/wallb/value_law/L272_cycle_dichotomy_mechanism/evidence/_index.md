---
name: wall/wallb/value_law/L272_cycle_dichotomy_mechanism/evidence
desc: |
  Machine evidence for L272: Consequence A ground truth, the M0
  revisit censuses (46,925 into-rung + 4,106 INTO-1 chains) with
  a synthetic control, the M1 identity over the 8 admitting
  pairs, B_1 = s r to r = 10 with the even-letter lemma and the
  r = 5 kill, the -s witness, M1-G with both controls, the M2
  floor with a corrupted control, the q = 3 inventory with the
  q = 21 abort contrast, the ride-append tables, and the block
  law as spine arithmetic. Quick ~1.1 s, full ~1.2 s.
tags: []
sources: []
created: 2026-07-24T00:55:50Z
updated: 2026-07-24T00:55:50Z
---

# wall/wallb/value_law/L272_cycle_dichotomy_mechanism/evidence

[[wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_index|..]]

[[wall/wallb/value_law/L272_cycle_dichotomy_mechanism/evidence/main.py|main.py]]:
Exact-integer verification of Consequence A on the 11 frontier rungs, the M0
off-cycle and anchor-side censuses (46,925 and 4,106 chains in full mode) with
a synthetic negative control, the M1 rung-price identity at the eight
loop-admitting pairs with the M1-G predecessor law and its controls, the -s
witness, B_1(r) = s r under a sound budget cap, the even-letter lemma, the r =
5 sub-2r kill by exhaustive partial-sum analysis, the on-cycle ride-append
tables, and the block law as spine arithmetic. `--quick` ~1.1 s, full ~1.2 s.

***

Run `python3 main.py` (add `--quick` for the reduced fences
r <= 5, E <= 24/22, inventory minima <= 10^4 and q = 21 sweep
<= 4 x 10^3 -- the whole battery runs in both modes; full mode
adds the exact count pins 46,925 / 4,106 and the q = 21 abort
pins 9,170 / 9,165 at the 2 x 10^4 sweep). Exit 0 = green; exact
integer arithmetic only. Quick ~1.1 s, full ~1.2 s.
