---
name: g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/verify
desc: |
  Standalone exhaustive check of the unconditional A1 discharge (the
  negative-lane lemma): all 524,286 nonempty parity words to length
  18 with the proof mechanism asserted cell by cell, wide block
  families to Gamma ~ 7303, and the B1 corollary on 60,047
  real-orbit cells.
tags: []
sources: []
created: 2026-08-01T11:26:51Z
updated: 2026-08-01T11:26:51Z
---

# g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/verify

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/_index|..]]

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/verify/a1_unconditional.py|a1_unconditional.py]]: The exhaustive A1 check (the lemma and its three-step proof are
in the docstring): n_min by brute-force ring scan to length 14 and by
the residue formula throughout (agreeing), A1 in the card's equational
form at every cell, the proof mechanism (m = n_min - 2^N < 0, m
realizes the same word, T^N(m) = y - 3^D < 0) asserted at every cell,
sharpness min(3^D - y) = 1, the 18 all-even words confirmed as exactly
the excluded degenerate case, and the B1 corollary on real orbits.
Writes its JSON census to the git-excluded output/ tree; exit 0 with
zero failures.

***

One standalone leg: the exhaustive A1 discharge, checking the lemma
in its equational form at every cell, the three-step proof mechanism
cell by cell, sharpness, the excluded all-even degenerate case, and
the B1 corollary on real orbits. Two independent n_min computations
must agree; the census output stays git-excluded.
