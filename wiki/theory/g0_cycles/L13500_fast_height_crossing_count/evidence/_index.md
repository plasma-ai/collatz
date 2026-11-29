---
name: theory/g0_cycles/L13500_fast_height_crossing_count/evidence
desc: |
  Exact checks of the steps in the proof of the count of fast crossings:
  the constants, the identities and inequalities on windows with shallow
  runs and long stretches, the determinant step on chains of windows,
  the count F(r) against the constant 95/2, and two controls.
tags: []
sources: []
created: 2026-11-29T10:34:35Z
updated: 2026-11-29T10:34:35Z
---

# theory/g0_cycles/L13500_fast_height_crossing_count/evidence

[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|..]]

[[theory/g0_cycles/L13500_fast_height_crossing_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13500_fast_height_crossing_count/evidence/main.py

The full run takes about two seconds; `--quick` uses shorter ranges.
Exit status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The constants of the selection and of the size estimates in
   [the proof](../_proof.md): `log2(3/2) < 3/5`, the margins of (C2),
   (S1), (S2), (S3) and (S6), the bound 22 on the variation, the bound
   `1/16` on the truncated sum, and `16^q(r) >= 16 * 48 r^2` for
   `r = 2..4000`.
2. On 400 windows built from prescribed parity words, with shallow runs
   and long stretches between the kept runs: the hop identity, the toll
   and its bound, the partial sums of Z with their 2-adic valuations,
   the greatest common divisor and the height, the saving in the form
   the proof bounds, the count of even steps, the product over the
   three places, and the variation of the three exponent profiles.
3. On 200 chains of windows whose hops are separated: the determinant
   is nonzero and its 2-adic valuation is the sum along the reverse
   diagonal.
4. A control with the separation dropped: on 200 pairs of two-run
   windows with equal hops the valuation of the determinant exceeds
   that sum, so the argument needs separated hops.
5. A control with integrality dropped: on the rational cycles of the
   words `1^k 0 1 0^(n-k-2)`, the vector cleared of its denominator has
   a negative saving.
6. At every circuit start of the orbits of the odd numbers below
   `2^18`: the depth is at most the bit height, and one circuit raises
   the bit height by at most `log2(3/2)` times the depth. No such orbit
   reaches 16 times its starting bit height.
7. The count: `ln F(r) < 95 r/2` for `r = 2..60`, the printed values of
   `ln F(r) / r` at `r = 2, 3, 4, 5`, the bracket of `ln F(2) / 2`
   between 47.43 and 47.44, and the constants of the bound used for
   `r >= 6`.

**What is not checked.** Theorem 3.1 of Evertse and Ferretti is an
input and is not rerun. The windows of check 2 do not satisfy the
bounds of a fast crossing, and no orbit of check 6 crosses a factor 16
at all: [the claim](../_index.md) is an upper bound, and these checks
test the steps of its proof, not instances of it. The finite checks
accompany the proof and do not replace it.
