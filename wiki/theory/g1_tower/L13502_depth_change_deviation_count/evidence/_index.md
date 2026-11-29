---
name: theory/g1_tower/L13502_depth_change_deviation_count/evidence
desc: |
  Exact and certified checks of the steps in the proof of the count of
  depths with few deviations: the elementary facts, the truncation and
  the transfer identity on rows with fitted partial matches, the
  grouping at the true scale of the exponents, the determinant on chains
  of scaled-down levels, the constants, the example and words followed
  by an integer, with two controls.
tags: []
sources: []
created: 2026-11-29T13:46:00Z
updated: 2026-11-29T13:45:13Z
---

# theory/g1_tower/L13502_depth_change_deviation_count/evidence

[[theory/g1_tower/L13502_depth_change_deviation_count/_index|..]]

[[theory/g1_tower/L13502_depth_change_deviation_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13502_depth_change_deviation_count/evidence/main.py

The full run takes about half a minute; `--quick` takes about five
seconds and shortens its ranges. Exit status 0 means every check
passed; the full run makes 45 checks.

Integer and rational arithmetic is exact. Real comparisons use ball
arithmetic and count only when they are certain for every real number in
the balls. The labels (T1) to (T7), (Q1) to (Q3) and (P1) to (P4) are
those of [the proof](../_proof.md).

**What is checked.**

1. The elementary facts of section 1 at the depths 6 to 40, 64, 65,
   1024 and 1025: the multiplier window, the fixed points of the
   constant choices with their valuations, the valuation of the join for
   all four pairs of constant words, the composition of hops and the
   concatenation rule.
2. On 34168 rows, sections 2 to 6. A row is two windows of a free
   length and an integer fitted by the Chinese remainder theorem to a
   matching suffix of the first window and a matching prefix of the
   second. Checked for every pair of constant words and several
   thresholds: the integrality and the bounds of (T1) and (T3), the
   pieces of (T2), the transfer identity (T4), the valuations, odd
   cofactors and order of (T5), the comparability (T6) in exact form,
   the grouping and divisibility of (Q1), the cofactor bound (Q2), the
   exact three-place product against the bound (P1), the sizes, the
   height bound and the three variation sums. 32768 of the rows are
   exhaustive, at the depths 8 and 11 with windows of length 3; the
   others are random, at depths 6 to 15 and at 1024, 1025 and 1500.
3. On 4500 rows at the true scale of the exponents, depths 1024 to
   1122 with budgets up to 64: the order of the valuations, (T6), the
   grouping with its span bound and its gaps, the number of groups and
   `s < 10 M`. On 1097 pairs of depths in one residue class modulo
   `g_k` with equal group counts: every column difference is strictly
   larger at the later depth, which is what section 9 uses.
4. On 100 chains of scaled-down levels, in dimensions 2, 3 and 4, with
   genuine partial matches: every permutation is enumerated, the reverse
   diagonal is the unique one of least 2-adic valuation, and the
   determinant is not zero and has that valuation.
5. The constants: the profile count below `2^(30 m)` and the count of
   the published theorem at the parameters used below `2^(50 m)` for
   dimensions 2 to 6000; the total against `2^(160 (k+2))` for budgets 0
   to 300; the margins of sections 1, 2, 5 and 11 and the disjoint
   windows at the depths 1024 to 1100, 2000 and 5000; the thresholds of
   sections 12 and 13, among them 321, 640, 641 and 51681; the numbers
   of the remark of section 14; and those of the fallback of section
   16.
6. The example of section 15: its positions, gaps and number of
   deviations on windows of free lengths, and the arithmetic of its
   budgets at the true depths.
7. On five words of the family followed by an integer for 36 hops: the
   hop law from the shortcut map, the boundary identities at the depths
   8, 9 and 10 with exact valuations, the interval for the boundary
   integer, and the exact identity of the remark of section 14.
8. Two controls. Of 828 pairs of depths closer than `g_k`, 218 break
   the order that section 9 needs. On 45 chains whose threshold is not
   tied to the earlier level, the reverse diagonal is not the unique
   least term in 22.

**What is not checked.** The published theorem is not rerun; the run
compares one displayed inequality of its source at these parameters,
which is not a check of the source's proof. No triple that violates the
boundary inequality of [the claim](../_index.md) is produced at any
depth: the claim is an upper bound, its proof needs no example, and
none is expected. The determinants are computed at scaled-down levels
with dimension at most 4; at the true scale only the exponents are
checked. The finite checks accompany the proof and do not replace it.
