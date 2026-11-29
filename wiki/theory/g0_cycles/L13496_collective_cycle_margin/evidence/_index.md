---
name: theory/g0_cycles/L13496_collective_cycle_margin/evidence
desc: |
  Exact certificate for the reciprocal mass of the points of nontrivial
  cycles, by two constructions that must agree; the lemmas and constants
  of the counting bound; the table of floors; the flat bound; the margin
  identity on rational cycles; and controls.
tags: []
sources: []
created: 2026-11-29T10:06:35Z
updated: 2026-11-29T11:17:03Z
---

# theory/g0_cycles/L13496_collective_cycle_margin/evidence

[[theory/g0_cycles/L13496_collective_cycle_margin/_index|..]]

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/_index|verify/]]: Independent verification records for L13496: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted on its conditions), the record L13496's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py

The full run takes about two seconds; `--quick` uses shorter ranges and
three rows of the table. Exit status 0 means every check passed.

Integer and fraction arithmetic is exact. Logarithms enter only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The lemmas of clause (a) of [the claim](../_index.md) on every start
   up to `3 * 2^j`, for every length `j <= 14`: the parity classes, the
   affine form, and its two consequences.
2. The constants of clause (a) as integer comparisons, and the weighted
   binomial bound for every `j <= 400`.
3. The certificate for the sum of `1/x` over the points of nontrivial
   cycles, as [the proof](../_proof.md) writes it out: the bounds `b_j`
   from the recursion, and the sum of `b_j / V_j` over `j = 67..400` in
   exact fractions.
4. A second certificate by a different enumeration: the thresholds by
   bisection and each tail as a direct sum of binomials. The two must
   give the same `b_j` for every j and the same sum, strictly between
   `683/1000` and `684/1000`, with its first eight decimals pinned.
5. The tail beyond `j = 400`, the total below `ln 2`, and the quarter.
6. The table of floors on the claim page, each row recomputed.
7. Clause (c): the constant of the bound, and a bracket for the count at
   which the bound first drops below a quarter.
8. The margin identity and the comparison of even and odd points on
   three positive rational cycles.
9. Controls, each of which must fail: one drop in place of four, three
   points per class in place of two, and a floor of `2^67` each leave the
   certified mass above `ln 2`; the trivial cycle; and a map on which
   every positive integer is periodic.

**What is not checked.** The published verification below `2^68` is an
input and is not rerun. No nontrivial cycle is known, so no check meets
one: the certificate bounds a count that the proof derives, and the
finite checks accompany that proof without replacing it.
