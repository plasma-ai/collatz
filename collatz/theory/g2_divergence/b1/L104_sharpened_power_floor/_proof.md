---
name: theory/g2_divergence/b1/L104_sharpened_power_floor/_proof
title: Proof of L104 (sharpened power-law size floor)
desc: |
  Proof of L104 (sharpened power-law size floor): L81's
  floor-agnostic mod-3 bridge consumed verbatim, then the two-line
  counting consumption of the sharpened root-uniform predecessor
  floor (L52, theta = 27/64, constant c_*) at the even root 3m+1 --
  with the load-bearing interface check that the consumed floor's
  quantifiers cover even roots.
tags: []
sources: []
created: 2026-07-23T20:57:32Z
updated: 2026-07-23T20:57:32Z
---

# Proof of L104 (sharpened power-law size floor)

***

Setting and notation as in the
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|claim statement]]:
C, T, B, V = 2^68, sigma_T, S_V, Pred, P_y, N_B as there, and

    c_* = 8095023335726428583502783 / 2166063406385685928716795904

(~3.7372e-3, an exact rational).

Inputs consumed:

- [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] parts (a), (b),
  (d) -- through L81's bridge, below.
- [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] Steps 1-3
  (the mod-3 bridge), consumed verbatim: those steps are
  floor-agnostic -- they never reference which counting floor is
  plugged in afterwards, only that the root class reached is "3 does
  not divide m'" (L81 _proof.md, Remark 1).
- The sharpened root-uniform predecessor floor --
  [[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]],
  the consumed certificate: for EVERY m in
  Z_{>=1} with 3 not dividing m and every real x >= m,
  P_m(x) >= c_* (x/m)^(27/64), with c_* the exact rational above;
  absolute constants, no exceptional roots, even roots and cycle
  members included.

**Interface check (load-bearing).** The consumed floor's quantifiers
have the SAME shape as
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s:
every positive-integer root m with 3 not dividing m -- m even, m = 1,
and hypothetical cycle members all included -- and every real
x >= m, absolute constants. The even-root coverage is load-bearing
here: the bridge's root m' = 3m + 1 is even (m odd).

Assume B is nonempty; we produce the witness and prove (i)-(iii).

## Steps 1-3: the mod-3 bridge (L81, verbatim)

[[theory/g2_divergence/b1/L81_power_law_size_floor/_proof|L81's proof]],
Steps 1-3, consuming only L9(a), (b), (d), the parity argument for
oddness of S_V elements, the congruence 3m + 1 == 1 (mod 3), and the
trivial-cycle computation C: 1 -> 4 -> 2 -> 1, produces: an odd m in
S_V with m > V; m' = 3m + 1 in B with m' > 3V and 3 not dividing m'
(this is (i)); and Pred(m') subset B (this is (ii)). Nothing in
those steps references the counting floor to be applied, so they
transfer unchanged.

## Step 4': counting at the sharpened exponent

Fix a real x >= m'. Step 3 gives
Pred(m') cap [1, x] subset B cap [1, x], so N_B(x) >= P_{m'}(x).
Step 2 gives 3 not dividing m', and m' is a positive integer, so the
sharpened floor applies at the root m' -- its statement covers even
roots explicitly, and m' = 3m + 1 is even -- for every real x >= m':

    P_{m'}(x) >= c_* (x/m')^(27/64).

Chaining the two inequalities and substituting m' = 3m + 1 gives
(iii). QED

## Remarks

1. **What this adds over L81.** The exponent of the unconditional
   in-corpus floor rises from 9/40 = 0.225 to 27/64 = 0.421875. Both
   floors hold simultaneously; with t = x/(3m+1) the exact crossover
   is c_* t^(27/64) >= (1/4) t^(9/40) iff t^(63/320) >= 1/(4 c_*)
   iff t >= (1/(4 c_*))^(320/63), which is ~1.87e9 (the comparison
   is exact rational-power arithmetic; `evidence/main.py` computes
   the exact integer crossover). Below it L81's larger constant
   wins; above it this floor dominates, the gap widening as a
   positive power.
2. **Uniformity discipline.** The 27/64 and c_* are the consumed
   floor's absolute constants, uniform in the root by its
   quantifiers -- an exact-rational certificate, not an
   extrapolation from finitely many roots. The family parameter
   appears only through the explicit (x/m')^(27/64) scaling. No
   finite-instance input anywhere in the chain.
3. **Computation.** No new computation is load-bearing: Steps 1-3
   are L81's one-line arguments; Step 4' cites the sharpened floor,
   whose certificate lives with its own claim
   ([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]).
   The crossover arithmetic in Remark 1 is
   illustrative, not load-bearing. Nothing here uses floating point.
