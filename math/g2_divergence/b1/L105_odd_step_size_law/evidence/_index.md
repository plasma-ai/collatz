---
name: g2_divergence/b1/L105_odd_step_size_law/evidence
desc: |
  Machine evidence for L105: part-(i) preimage and ray-face censuses,
  the cleared chain identity and all faces (upper, Cap-1, repaired
  integer-W Cap-2, SL(1/2) packaging, window) over the full chain
  box, the exact (17, 11) real-W witness with its boundary
  W* = 35937/3367, the 2478/85/0 sweep-record reproduction, and the
  3n-1 / 5n+1 cousin controls.
tags: []
sources: []
created: 2026-07-23T21:27:41Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L105_odd_step_size_law/evidence

[[g2_divergence/b1/L105_odd_step_size_law/_index|..]]

[[g2_divergence/b1/L105_odd_step_size_law/evidence/main.py|main.py]]: Exact
checks of SL(eps): the part-(i) branch-node census with the ray faces, the
cleared chain identity with the Cap-1 and integer-W Cap-2 faces over every
backward chain in the historical box (2478 chains, exactly 85 real-W
violations, zero integer-W), the (17, 11) witness and its failure boundary W*,
the eps = 1/2 packaging, the window 2^E v_0 > 3^r, and the flipped-face 3n - 1
and 5n + 1 cousin controls. Integer/Fraction arithmetic; ~0.2 s.

[[g2_divergence/b1/L105_odd_step_size_law/evidence/verify/_index|verify/]]:
Second-route check for L105 from the fresh-context adversarial round: the
repaired integer-W Cap-2 face hunted in a 9x extended box (22,766 chains, zero
integer-W violations, 285 real-W violations persisting as control), the filed
2478/85/0 record reproduced by an independent enumerator, the boundary W*
derived from the equality case rather than copied, all 85 real-W failure windows
verified integer-free, and the analytic core stressed at extremes. Exit 0 = all
attacks survived.

***

`main.py` is the single entry point (`--quick` shrinks only the
part-(i) census range); every decided inequality is exact integer or
Fraction arithmetic, and the docstring lists the six check legs.
