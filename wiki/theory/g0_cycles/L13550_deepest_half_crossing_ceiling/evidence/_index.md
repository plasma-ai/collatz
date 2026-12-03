---
name: theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence
desc: |
  Exact checks of the steps in the proof of the count of fast crossings
  from the deepest half of their runs: the constants, the retention
  rule on lists of depths, the identities and inequalities on windows
  of orbits with omitted runs between the retained ones, the
  determinant step on families of windows, the count F(r) against
  r^22 e^(A r + 81), the numbers behind the thresholds, and three
  controls. No fast crossing occurs in the runs, so the checks test the
  steps of the proof and not instances of the claim.
tags: []
sources: []
created: 2026-12-03T03:05:06Z
updated: 2026-12-03T03:05:06Z
---

# theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence

[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|..]]

[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/main.py

The run takes about a second; `--quick` uses shorter ranges. Exit
status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The rational constants of Sections 2 to 5 and 7 of
   [the proof](../_proof.md): `log2(3/2) < 3/5`; the margins of (C2),
   (R1), (R2), (S2), (S3) and (S6); the bounds 34 and 100 on the
   exponents and on their variation; the grid `150 s`, whose loss
   `12/600` leaves `7/600 > 1/100` of the surplus `19/600`; the hop
   bounds; that `q(r) = ceil(log16(276 r^2))` is the least integer with
   `16^q(r) >= 276 r^2`, for `r = 2..4000`; and `(8/5)^4 < 8`.
2. The retention rule on 2000 lists of 2 to 40 depths: the deepest
   `ceil(p/2)` hold at least half of the total depth W, and for a scale
   U below `W/23` the retained runs satisfy `s <= ceil(r/2)`,
   `D >= W/2 - U/4` and `V <= D + U/2`.
3. On 400 windows of orbits, each the least positive integer that
   follows a prescribed word of 4 to 12 circuits, with the retained
   runs chosen by the rule and every other run left in the stretches:
   the hop identity, the toll and its bound, the partial sums of Z with
   their 2-adic valuations, the greatest common divisor and the height,
   the saving in the form the proof bounds, the count of even steps,
   the product over the three places, the variation of the three
   exponent profiles, and the two bounds `e_0 <= D + O` and `O <= V`.
   In 347 of the windows an omitted run lies between retained ones.
4. On 200 families of windows whose hops are separated: the
   determinant is nonzero and its 2-adic valuation is the sum along
   the reverse diagonal.
5. At every circuit start of the orbits of the odd numbers below
   `2^16`: the depth is at most the bit height, and one circuit raises
   the bit height by at most `log2(3/2)` times the depth. No such orbit
   reaches 16 times its starting bit height.
6. The count: the enclosures of A', A, C and `c_g`, and of the constant
   51.84 for the grid `300 s`; `ln((s-1) P(s)^3 N_EF(s)) < g(s)` for
   `s = 2..200`; `q(r) <= r` and `2 * 10^4 r^2 <= 16^(r+3)` up to
   `r = 4000`; `ln F(r) < A r + 22 ln r + 81` and `ln F(r) < 95 r/2`
   for `r = 2..400`; the printed values of `ln F(r)` at
   `r = 3, 4, 5, 6`; that `ln F(r) - A r - 22 ln r` is largest at
   `r = 3` on that range, below 35.28; and the constant 80.92.
7. The thresholds: the five numbers of (T1); (T1) and (T2) in their
   sufficient forms at `x = T(delta)`, `2 T(delta)` and `10 T(delta)`
   for `delta = 1, 1/2, 1/10, 1/25, 1/1000`; (T1) with the exact count
   at `delta = 1`, `x = 30000`, where `r = 1681`; for (c2),
   `ln(log2 3) - (ln 16)/7 > 0.0644`, `ln(log2 3) - (ln 16)/6 < 0`, and
   `psi(159) > 0 > psi(158)` with the exact `F(6)`; and the numbers of
   (c3).

**Controls.**

- Retaining the shallowest `ceil(p/2)` runs breaks `D >= W/2 - U/4`,
  on 1955 of the 2000 lists.
- The 400 windows of check 3 are not fast crossings. On every one of
  them `D - h_f - b O` is negative and the saving `sigma` is negative,
  so the growth of (C2) is what gives (R2) and (S1).
- On 200 pairs of two-run windows with equal hops the valuation of the
  determinant exceeds the reverse-diagonal sum, so the argument needs
  separated hops.

**What is not checked.** Theorem 3.1 of Evertse and Ferretti and L328
are inputs and are not rerun. The windows of check 3 do not satisfy
the bounds of a fast crossing, and no orbit of check 5 crosses a
factor 16 at all: [the claim](../_index.md) is an upper bound, and
these checks test the steps of its proof, not instances of it. The
thresholds of claims (b), (c1) and (c3) are proved for every x beyond
`T(delta)`; check 7 confirms their numbers and samples them. The
finite checks accompany the proof and do not replace it.
