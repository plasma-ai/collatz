---
name: wall/wallk/L157_consumption_necessity_cells/evidence
desc: |
  Machine evidence for L157: the cycle anchors (charter trivial
  cycle, cousin cycles at 1, 5, 17), the exhaustive mirror-bijection
  and fiber-B-isomorphism sweep, the five witness-free divisibility
  certificates, the (7, 11) rotation-exactness contrast, the
  two-directional localization equivalence, and the boundary-example
  exhibit.
tags: []
sources: []
created: 2026-07-23T20:31:37Z
updated: 2026-07-23T20:31:37Z
---

# wall/wallk/L157_consumption_necessity_cells/evidence

[[wall/wallk/L157_consumption_necessity_cells/_index|..]]

[[wall/wallk/L157_consumption_necessity_cells/evidence/main.py|main.py]]: Exact
integer/Fraction verification of the lap anchors (the charter
trivial cycle and the cousin cycles at 1, 5, 17, words rebuilt from
the actual orbits), the mirror bijection and fiber B-isomorphism
exhaustively over the cell sweep (m < 8, A < 12 full), the five
witness-free divisibility certificates, the (7, 11) contrast with
hits exactly at the 17-cycle's 7 rotations, the two-directional
localization equivalence, and the (2, 3) boundary example.

***

`main.py` (shared tools harness, exact integer/Fraction arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s over cells m < 6,
A < 10; full ~0.1 s over the claim's sweep m < 8, A < 12) checks, in
order: the lap anchors -- the charter trivial cycle x = 1, V = (2) in
cell (1, 2) and the cousin cycles at 1, 5, 17 with their words
reconstructed from the actual M_{3,-1} orbits, including
rho = 2363 = 17 x 139 and each mirror witness; the mirror bijection
and per-cell fiber B-isomorphism (multiset equality of B-data) over
every cell of the sweep; the five witness-free certificates of
Theorem 2 with their D values 23, 5, 47, 13, 101 over full
inventories; the (7, 11) contrast (210-word inventory, divisibility
hits exactly at the 17-cycle's 7 rotations, quotients rho/139 =
{17, 25, 37, 41, 55, 61, 91}); the localization equivalence in both
directions on every swept cell (each divisibility hit's constructed
witness x = rho/|D| solves the cycle equation at c = sign(D) as a
positive integer; hit-free cells admit no integral solution at
either sign); and the boundary example in cell (2, 3) (the
mu-invariant sentence "every integral solution satisfies c x < 0" is
true over both fibers).
