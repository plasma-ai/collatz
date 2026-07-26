---
name: g2_divergence/div/L169_index_fixed_record_identity/evidence
desc: |
  Machine evidence for L169: the window identity, cocycle
  recursion, and seed washout re-run fresh at every position and
  depth on all three drivers (3x+1 from 27, 3n-1 from 17, 5x+1
  from 7), the order table for 2 mod p^j, window exactness via
  equal-window record agreement, and the excluded depth-2 atom.
  Exact integer arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:37:38Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/div/L169_index_fixed_record_identity/evidence

[[g2_divergence/div/L169_index_fixed_record_identity/_index|..]]

[[g2_divergence/div/L169_index_fixed_record_identity/evidence/main.py|main.py]]: Exact
integer verification on full orbits of all three drivers (3x+1 from
27, 3n-1 from 17, 5x+1 from 7): the window identity (a) at every
tabled position and depth, the cocycle recursion (b) at every step,
seed washout (c) with a can-fail early-disagreement leg, window
exactness and minimality on real repeat groups, the excluded
depth-2 atom, and the ord(2 mod p^j) table. Exit 0 = green, ~0.1 s.

[[g2_divergence/div/L169_index_fixed_record_identity/evidence/verify/_index|verify/]]:
Second-route check for L169 from the fresh-context adversarial round,
implemented fresh from the statement alone: 200-bit random seeds across all
three drivers at depths to j = 14 (p = 3) / 9 (p = 5); ENGINEERED GIANT LETTERS
(seeds constructed with v_2(qn + d) = t for t up to 40) stressing the 2^{-gap}
inverses far beyond natural letter sizes; and abstract letter words with no
integers behind them, confirming the clause-(c) well-definedness reading. Exit
0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check.
