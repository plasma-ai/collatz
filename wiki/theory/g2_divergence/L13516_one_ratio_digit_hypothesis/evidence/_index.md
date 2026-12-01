---
name: theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence
desc: |
  Checks of the constructions behind the endpoint inequality and the
  results on the hypothesis (T): the reversed orbit, the queue and the
  bridges of section 2, the paths and polynomials of section 4, the
  bounds on the sum of squared distances of section 5, the integer
  shadow of section 6 on orbits, and the rounded division of section
  7. The hypotheses are open and no floor is tested.
tags: []
sources: []
created: 2026-11-30T22:53:00Z
updated: 2026-11-30T22:53:00Z
---

# theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence

[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|..]]

[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence/main.py

Exit status 0 means every check passed. The arithmetic is exact, in
integers and rationals, except where a check says "in double
precision".

**What the checks can and cannot show.** The hypotheses (F) and (T)
are open, and the floors of the claim are conditional on them: nothing
here tests them. Clause (a) is unconditional, but its left side is a
value of the transform, which the run does not compute. What the run
does is execute each construction of the proofs on real orbits and on
sampled integers, and check each identity and inequality the proofs
take from it. A failure would show an error in a step. The proofs are
the arguments on the [proof page](../_proof.md).

**What is checked.** Section and equation numbers are those of the
proof page.

1. **Section 2, on orbits.** For the seeds 1 to 400 and seven seeds of
   up to 200 binary digits, and 30, 60 and 90 steps: the reversed
   sequence `v_j` and its error `R_j`, with the sum (2.2) below
   `5.158 e` and the bound (2.3); the queue; the identity (2.4) for two
   choices of the letters allowed by the event, the flat one and the
   deepest one; and at every free time the integrality of
   `3^(d_i) y_(T-3i)` and the bound on the distance of `z_i` from the
   integers. In double precision: the three stated upper roundings of
   the constants.
2. **Section 2, a block of free times.** For `G <= 60` the weighted
   count of paths from 0 to 0 that stay at most 0 equals
   `C(2G, G) - C(2G, G + 2)`, and `p_G >= (G + 2)^(-3/2)`.
3. **Section 4.** For 200 sampled paths: `|u_j| < 2`, the sum of the
   `|u_j|` is at most `2k`, `D_(1/10)(m) <= 20 k + 3` and
   `m >= (3/2)^J 2^(-k)`; and their polynomial has the value
   `2 q^J x_J` and the valuation `1 + J + v_2(x_J)`. For every m from 2
   to 20000: the nearest integers to `m q^j` form a path with digits
   within 2, zero between two near phases, and `k <= 2 D_(1/10)(m) + 1`.
   For 200 sampled polynomials: the prefixes lift to a path of positive
   integers. For `m = 3^L + 1`, `4 <= L <= 40`: the two digit sequences
   of Remark 4.2.
4. **Section 5.** For 199 integers and 400 sampled rationals, at
   `eps = 1/10` and `1/20`: the two bounds (5.2), with the sum of
   squared distances computed exactly, and its change by at most `3/2`
   on rounding to the nearest integer. In double precision, for
   `p = 1/3`: the two bounds (5.1) at 150 points.
5. **Section 6, on orbits.** For the seeds 1 to 200 and the seven large
   seeds, and `t = 0, 3, ..., 90`: the shadow `w_j` is an integer and
   `U_j` obeys its recursion; the sum of `min(1, U_j)` is at most
   `3.3 e^2 + 0.87 e`; at most `10 (3.3 e^2 + 0.87 e)` phases before t
   are far; `m q^t = y_0 + U_t <= y_0 + (3^e - 1)/2`; the phases above
   1 from t on number at most `1 + log_(3/2)(n + 1 + 3^e)`; and
   `m >= (3/2)^t`.
6. **Section 7.** For every m from 2 to 20000: the nearest integers to
   `m (8/27)^i` end at 1 or 2, their steps are within 17 and zero
   between two near phases, and the non-zero steps number at most
   `2 D_(1/100)(m) + 1`. Where the number of non-zero steps is at most
   3, m lies in the set of states of the game of L13506 reached with
   one more paid move, built from the definition.
7. **Controls, section 8.** The seed -1; the seed `1/7`; the cycle 5,
   7, 10 of `3x - 1`; the seeds `2^t - 1`.

`--quick` uses fewer seeds, sampled points and paths, and stops at 4000
in checks 3 and 6.
