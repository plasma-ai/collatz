---
name: theory/g2_divergence/b1/L190_b_floor_theta3/_proof
title: Proof of L190 (B-floor at theta_3 = 149/256)
desc: |
  Proof of L190 (B-floor at theta_3 = 149/256): L81's floor-agnostic
  mod-3 bridge consumed verbatim, then the two-line counting
  consumption of the k = 3 ladder rung (L148) at the even root
  3m + 1 -- L104's Step 4' re-run one rung up, with the load-bearing
  interface check that the consumed floor's quantifiers cover even
  roots.
tags: []
sources: []
created: 2026-07-23T21:41:19Z
updated: 2026-10-07T20:22:46Z
---

# Proof of L190 (B-floor at theta_3 = 149/256)

***

Setting and notation as in the
[[theory/g2_divergence/b1/L190_b_floor_theta3/_index|claim statement]]:
C, T, B, V = 2^68, sigma_T, S_V, Pred, P_y, N_B as there, and

    c_3 = 1441224530791897 / 46687012164942079588

(~3.087e-5, an exact rational).

Inputs consumed:

- [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] parts (a),
  (b), (d) -- through L81's bridge, below.
- [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] Steps 1-3
  (the mod-3 bridge), consumed verbatim: those steps are
  floor-agnostic -- they never reference which counting floor is
  plugged in afterwards, only that the root class reached is "3 does
  not divide m'" (L81 _proof.md, Remark 1).
- [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] (the k = 3
  ladder rung): for EVERY m in Z_{>=1} with 3 not dividing m and
  every real x >= m, P_m(x) >= c_3 (x/m)^(149/256), with c_3 the
  exact rational above; absolute constants, no exceptional roots,
  even roots and cycle members included.

Template: [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]
(the same statement at the 27/64 rung). L81's _proof.md Remark 1
(the bridge is floor-agnostic) authorizes exactly this substitution:
any root-uniform floor with those quantifiers chains identically
through Steps 1-3. The proof below is L104's with L148 in place of
the 27/64 floor; nothing else changes.

**Interface check (load-bearing).** L148's quantifiers have the SAME
shape as
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s
and L104's consumed floor: every positive-integer root m with 3 not
dividing m -- m even, m = 1, and hypothetical cycle members all
included -- and every real x >= m, absolute constants. The even-root
coverage is load-bearing here: the bridge's root m' = 3m + 1 is even
(m odd).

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

## Step 4': counting at theta_3 = 149/256

Fix a real x >= m'. Step 3 gives
Pred(m') cap [1, x] subset B cap [1, x], so N_B(x) >= P_{m'}(x).
Step 2 gives 3 not dividing m', and m' is a positive integer, so
L148 applies at the root m' -- its statement covers even roots
explicitly, and m' = 3m + 1 is even -- for every real x >= m':

    P_{m'}(x) >= c_3 (x/m')^(149/256).

Chaining the two inequalities and substituting m' = 3m + 1 gives
(iii). QED

## Remarks

1. **What this adds over L104; the crossover ladder.** The exponent
   of the certified in-corpus B-floor rises from 27/64 = 0.421875 to
   149/256 = 0.58203125; the constant drops from c_* ~ 3.7372e-3 to
   c_3 ~ 3.087e-5. All family floors hold simultaneously; with
   t = x/(3m+1) the pointwise-max switches at exactly-bracketed
   crossovers (machine leg, exact integer comparisons at common
   exponent denominator 1280): 9/40 -> 27/64 in (1.8e9, 1.9e9)
   (L104's ~1.87e9); 27/64 -> 149/256 in (1.0e13, 1.1e13); 9/40 ->
   149/256 in (8e10, 9e10). So this floor dominates the prior ladder
   pointwise for t beyond ~1.1e13, and at exponent grade
   unconditionally (the gap widens as a positive power).
2. **Witness bookkeeping.** As in L81/L104: any m in S_V works, no
   minimality used; under L9(d) the floor instantiates at (the
   successor of) any B-orbit minimum; the constant improves with
   smaller m.
3. **Face discipline of the consumed rung.** L148's engine is
   upper-face-only in its SL consumption (recorded on its own
   pages); the lower faces and the realizability window are not
   consumed anywhere in it, and L81's Steps 1-3 consume no SL face
   at all. No link of this composition rests on a lower SL face.
   This discipline is what insulates the composition from the SL
   Cap-2 episode: the lower Cap-2 face of
   [[theory/g2_divergence/b1/L105_odd_step_size_law/_index|L105]] was
   refuted as frozen and repaired to integer-W form on its own page,
   with zero impact here (a non-impact verified at the old record,
   carried as this remark rather than a dependency).
4. **Computation.** No new computation is load-bearing: Steps 1-3
   are L81's verified one-line arguments; Step 4' cites L148, whose
   exact certificate lives with that claim. The crossover arithmetic
   in Remark 1 is illustrative, not load-bearing. Nothing here uses
   floating point.
