---
name: theory/g2_divergence/b1/L191_b_floor_theta4/_proof
title: Proof of L191 (B-floor at theta_4 = 41/64)
desc: |
  Proof of L191 (B-floor at theta_4 = 41/64): L81's floor-agnostic
  mod-3 bridge consumed verbatim, then the two-line counting
  consumption of the k = 4 ladder rung (L149) at the even root
  3m + 1 -- L104's Step 4' re-run at the top certified rung, with
  the load-bearing interface check that the consumed floor's
  quantifiers cover even roots.
tags: []
sources: []
created: 2026-07-23T21:41:19Z
updated: 2026-10-07T20:07:39Z
---

# Proof of L191 (B-floor at theta_4 = 41/64)

***

Setting and notation as in the
[[theory/g2_divergence/b1/L191_b_floor_theta4/_index|claim statement]]:
C, T, B, V = 2^68, sigma_T, S_V, Pred, P_y, N_B as there, and

    c_4 = 236623599 / 222935164968095780060

(~1.0614e-12, an exact rational).

Inputs consumed:

- [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] parts (a),
  (b), (d) -- through L81's bridge, below.
- [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] Steps 1-3
  (the mod-3 bridge), consumed verbatim: those steps are
  floor-agnostic -- they never reference which counting floor is
  plugged in afterwards, only that the root class reached is "3 does
  not divide m'" (L81 _proof.md, Remark 1).
- [[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] (the k = 4
  ladder rung): for EVERY m in Z_{>=1} with 3 not dividing m and
  every real x >= m, P_m(x) >= c_4 (x/m)^(41/64), with c_4 the
  exact rational above; absolute constants, no exceptional roots,
  even roots and cycle members included (its quantifiers are the
  same shape as
  [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]]'s, one rung
  down).

Template: [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]
(the same statement at the 27/64 rung). L81's _proof.md Remark 1
records that its bridge is floor-agnostic: any root-uniform floor
with those quantifiers chains identically, so each new rung theta'
lands an analog by the same two-line consumption, and L104's card
states the interface check such a rung must pass. The proof below is
L104's with the k = 4 rung in place of the 27/64 floor; nothing else
changes.

**Interface check (load-bearing).** The consumed rung's quantifiers
have the SAME shape as
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s
and L148's: every positive-integer root m with 3 not dividing m --
m even, m = 1, and hypothetical cycle members all included -- and
every real x >= m, absolute constants. The even-root coverage is
load-bearing here: the bridge's root m' = 3m + 1 is even (m odd).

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

## Step 4': counting at theta_4 = 41/64

Fix a real x >= m'. Step 3 gives
Pred(m') cap [1, x] subset B cap [1, x], so N_B(x) >= P_{m'}(x).
Step 2 gives 3 not dividing m', and m' is a positive integer, so the
k = 4 rung applies at the root m' -- its statement covers even roots
explicitly, and m' = 3m + 1 is even -- for every real x >= m':

    P_{m'}(x) >= c_4 (x/m')^(41/64).

Chaining the two inequalities and substituting m' = 3m + 1 gives
(iii). QED

## Remarks

1. **Crossover honesty (the recomputed ladder).** All four family
   floors hold simultaneously; with t = x/(3m+1), exact
   integer-certified brackets (machine leg, common exponent
   denominator 1280): this floor overtakes 9/40 at t in (2e27,
   3e27), and overtakes the 149/256 floor
   ([[theory/g2_divergence/b1/L190_b_floor_theta3/_index|L190]]) only at t
   in (1e127, 1e128) -- the pointwise-max ladder runs 9/40 (t <
   ~1.87e9) -> 27/64 (to ~1.0-1.1e13) -> 149/256 (to ~1e127-1e128)
   -> 41/64 (beyond). Strongest at exponent grade unconditionally;
   pointwise-dominant only at astronomical scales -- both facts
   exact, neither traded for the other. The constant decay along
   the ladder is the rung certificates' price: c_4 ~ 1.0614e-12 vs
   c_3 ~ 3.087e-5.
2. **Witness bookkeeping.** As in L81/L104/L190: any m in S_V works,
   no minimality used; under L9(d) the floor instantiates at (the
   successor of) any B-orbit minimum; the constant improves with
   smaller m.
3. **Face discipline of the consumed rung.** The rung family's SL
   consumption is upper-face-only at every certified k (recorded on
   L148's card for k = 3 and on L149's card for k = 4); the lower
   faces and the realizability window are not
   consumed anywhere in it, and L81's Steps 1-3 consume no SL face
   at all. No link of this composition rests on a lower SL face.
   This discipline is what insulates the composition from the SL
   Cap-2 episode: the lower Cap-2 face of
   [[theory/g2_divergence/b1/L105_odd_step_size_law/_index|L105]] was
   refuted as frozen and repaired to integer-W form on its own page,
   with zero impact here (a non-impact verified at the old record,
   carried as this remark rather than a dependency).
4. **Computation.** No new computation is load-bearing: Steps 1-3
   are L81's verified one-line arguments; Step 4' cites the k = 4
   rung, whose exact certificate lives with its own claim
   ([[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]]). The
   crossover arithmetic in Remark 1 is illustrative, not
   load-bearing. Nothing here uses floating point.
