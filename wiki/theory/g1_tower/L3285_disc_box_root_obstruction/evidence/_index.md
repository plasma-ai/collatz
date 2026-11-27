---
name: theory/g1_tower/L3285_disc_box_root_obstruction/evidence
desc: |
  Exact disc bases, rational-center controls and overlapping product
  lattices, including a cyclic prefix extended by a formal H1 tail.
tags: []
sources: []
created: 2026-10-26T15:55:00Z
updated: 2026-10-26T16:05:19Z
---

# theory/g1_tower/L3285_disc_box_root_obstruction/evidence

[[theory/g1_tower/L3285_disc_box_root_obstruction/_index|..]]

[[theory/g1_tower/L3285_disc_box_root_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3285_disc_box_root_obstruction/evidence/main.py
```

This normally takes seconds. The proof, not the finite tests, establishes
the universal box and rational-center assertions. All finite inputs are
constructed in the code, using python-flint and the repository Checker.

The tests reconstruct the full box basis and its determinant at four
parameter choices, translate its generators to integral and nonintegral
centers in the same disc, and check the rational-center short pair.
The window leg imports the explicit affine-product construction from
L3284's evidence. It checks six adjacent windows of degree twelve with
three product rows each, exact Hermite and reduction transformations,
integer Taylor reconstruction, every Hasse divisibility, raw and
primitive heights, union ranks and common gcds. The controls are the
seed-seven bank, the 3x-1 fixed point and a 5x+1 cycle. Formal h=3 and
binary-parity depth tapes are compared without asserting an infinite
integer realizer. Primitive heights are diagnostics: dividing content
does not assert membership in the original lattice.

The splice leg retains the seed-seven shortcut prefix through time 256,
then appends odd runs of lengths 1,2,3,... separated by single even
steps. It reconstructs one compatible finite residue and checks that
the six early window lattices coincide exactly with the cyclic ones.
It also computes six later windows. The accompanying
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape|argument proves the formal H1 property and limits the finite test's conclusion]].

No finite gcd or rank observation is treated as a cofinal escape
theorem. Cached output and private files are not inputs.
