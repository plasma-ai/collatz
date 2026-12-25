---
name: theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence
desc: |
  Certified constants and the hop inequality on real orbits.
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence

[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|..]]

[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence/main.py

The full run reads the orbits of the seeds below 20000 and takes about
twenty seconds; `--quick` reads the seeds below 2000 and takes a few
seconds. Both modes run every check. The program uses python-flint and
the repository's checker, and writes no files.

**Arithmetic.** Integers are exact, and the weights mu are rationals,
so every comparison on an orbit is exact. Real constants are balls of
256 bits; a comparison counts only when it holds for every real number
in the balls, and a printed decimal passes only when the ball lies in
the interval that its truncation names.

**What is checked.**

- The constants: `g(2/5) = s*`; the root `f*` of `g(f) = 1/2` by
  certified bisection to width `2^-200`, with `g(lo) > 1/2 > g(hi)` at
  the ends; the decimals of `s*`, `f*`, `mu*`, `3 - 2 mu*`,
  `3/2 - mu*`, `g(1/2)`, `a_1` and `(1 - a_1)/a_1`, where
  `g(a_1) = 5711/10000`; the decimal of the ratio
  `gamma = 100 (alpha - 1)/(100 - 37 alpha)` of the formal word of
  L13495, with `mu* < gamma < 3/2`; and
  `alpha - 1 < mu* < 3/2 < 1/(alpha - 1)`.
  The bisection relies on g being decreasing, which section 7 of
  L13495's proof page proves.
- Clause (a) on real orbits followed to 1: for every pair of
  consecutive pd anchors and every time between them, the bound
  `c_(r+1) - t <= d_t + G_r`, and at the weights 3/5, 1, 6/5, 121/100,
  3/2 and 17/10 the inequality `(1 + mu) d_t >= mu b_(r+1) - G_r` at
  every mu-dominated time. The mu-dominated times come from a suffix
  maximum of `mu d_u - u`; on an orbit that reaches 1 this is exact,
  since every later score on the cycle 1, 2 is below the score at the
  first 1. A recomputation from the definition confirms the flags on
  the seeds below 300.
- A pinned witness: on the orbit of 37 the hop from the pd anchor 0 to
  the pd anchor 4 (value 7) has `b_0 = 1`, `G_0 = 3` and `b_1 = 3`, and
  the time 1 (value 56, depth 0) is 1-dominated with equality in (a).
- Controls that must fail: the weakened inequality
  `mu d_t >= mu b_(r+1) - G_r`, without the term `d_t` on the left,
  fails at every weight. Equality occurs in the first bound, and in (a)
  at several weights.

**What is not checked.** Clauses (b), (c) and (d): they concern
divergent orbits that satisfy H1, which no computation reaches, and
the orbits read here satisfy neither. The remark of L13495 that (c)
and (d) cite is not rerun, and the limits of the proof are not tested.
The words that the card cites from L1453 and L13495 are not built here;
only the limit ratio of the second is evaluated.
