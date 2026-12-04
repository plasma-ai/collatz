---
name: research/g2_divergence/b1/bad_set_structure_l9
desc: |
  The gap L9 leaves open: density(B) = 0, via B = union of PredTree(m)
  over never-dipping m > 2^68. The live door needs a within-window tree
  bound plus a +1-specific excursion-control invariant; the
  residue-class/scaled-cutoff route and the annealed Kesten tree bound
  are dead. Leads test non-realization instruments (Furstenberg slicing,
  Erdos ternary digits) after choice and compactness arguments failed,
  and read the Applegate-Lagarias majorant as unprobed machinery for the
  within-window alien-tree bound, the excursion wall untouched.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-12-04T05:14:11Z
---

# research/g2_divergence/b1/bad_set_structure_l9

[[research/g2_divergence/b1/_index|..]]

[[research/g2_divergence/b1/bad_set_structure_l9/doors/_index|doors/]]: Doors of L9: the open density-zero program -- bounding the bad
set's density through the predecessor-tree decomposition of
L9(d), with its closed residue-class/scaled-cutoff sub-route and
the live within-window-plus-excursion-control re-aim.

[[research/g2_divergence/b1/bad_set_structure_l9/leads/_index|leads/]]: Leads of L9: the dead choice-conservativity grave (no reopening
condition; arithmetic-hierarchy ledger banked), the dead compact
never-dip skeleton (the coefficient-vs-threshold split), the
Furstenberg slicing import (the proved instance of the required
statement shape), the Erdos-ternary pre-test (the banked table's
consumer), and the open alien-tree majorant (the density-zero
door's former no-upper-bound premise contradicted by the
Applegate-Lagarias majorant half; S3 wall untouched).

[[research/g2_divergence/b1/bad_set_structure_l9/routes/_index|routes/]]: Routes of L9: the dead annealed Kesten tree bound -- the killed
branching-walk attack on the density-zero door, killed by twin
blindness, non-summability of the critical coefficient, and the
quenched/excursion gaps.

***

These approaches concern [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]].
The claim card owns its precise statement, proof or refutation, evidence, and
verification standing. This collection retains useful observations, candidate
constructions, and obstructions; each entry states its own support and limits.

**A reduction through the families `3^a m - 1` (report).** From a
working text; a second reader derived the implication again. Nothing
here is proved about a tree. Write G for the set of the positive
integers that reach 1 under T, and `P(x)` for the set of the positive
integers whose orbit under T passes through x; clause (d) of L9 writes
the bad set as a union of such trees. Two statements:

- (EQ) for every `x_0 >= 1` with `x_0 = 2 (mod 3)` there is B such
  that, for infinitely many `a >= 1`, some `m <= B` has `3^a m - 1`
  in `P(x_0)`;
- (S) for every `m >= 1` there is `a_0` with `3^a m - 1` in G for
  every `a >= a_0`.

Together they give that every positive integer reaches 1. If n does
not, its orbit has an odd term x, and the next term
`x_0 = (3x + 1)/2` is 2 modulo 3 and does not reach 1. Then no member
of `P(x_0)` reaches 1, and by (EQ) one `m <= B` has `3^a m - 1`
outside G for infinitely many a, against (S). The families are where
the starts `2^a m - 1` land: `T^a(2^a m - 1) = 3^a m - 1`. (S) is the
conjecture on those families. (EQ) asks a tree to meet a set with
about `B log X` members below X, and the working text names no method
for it.

Data, computed in that work and by its second reader and not rerun;
the programs are not in the repository. For the twelve targets tried,
the least m with `x_0` on the orbit of `3^a m - 1` stays bounded for
`a <= 160`: it is at most 4 for `x_0 = 5` and at most 2633 for
`x_0 = 1013`. For `3x - 1`, where the families are `3^a m + 1`, each of
the three basins holds some `3^a m + 1` with `m <= 23` at every
`a <= 160`. For `5x + 1` the same implication holds with the families
`(5^a m - 1)/3`, and the analogue of (EQ) fails in the data: for every
a from 13 to 36 no `m <= 3000` lands in a known cycle. The second
reader's reading is that (EQ) holds where the trees have positive
density and fails where they are thin.
