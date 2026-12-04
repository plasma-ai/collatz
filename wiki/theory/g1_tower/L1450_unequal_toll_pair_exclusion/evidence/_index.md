---
name: theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence
desc: |
  Exact finite checks of the unequal-toll determinant, its gcd floor,
  the fixed-gap schedule's boundary estimates and prefix transfer,
  and reset identities on the cyclic comparison maps.
tags: []
sources: []
created: 2026-10-24T17:11:30Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|..]]

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root through `uv run --no-sync python`.
The default run takes a few seconds and uses exact integers and rational
numbers. It needs only the repository's Python environment.

The finite domains are all `1<=d,e,f<=8` with `e>=d`, `1<=g,h<=5`,
and the three map parameters `(3,1)`, `(3,-1)`, `(5,1)`; every integer
`500<=d<=5000` for the schedule's inequalities; 17 schedule residues
starting at depth 500; and a six-run prefix starting at depth 24 for
the cylinder-to-seed transfer. The unequal-toll checks include actual
no-wrap equalities. A separate exact comparison tests the positive-depth
cycles of all three maps and the 3x-1 fixed point separately.

These checks test the algebra and interfaces. They neither enumerate the
infinite schedule nor prove a general exclusion of H1 words. The universal
quantifiers are carried by the written proof. No external input files or
cached outputs are required.
