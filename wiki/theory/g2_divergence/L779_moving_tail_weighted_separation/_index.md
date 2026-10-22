---
name: theory/g2_divergence/L779_moving_tail_weighted_separation
title: Moving-tail forcing and a source-only three-adic separator
desc: |
  L779: the centered forcing budget permits tails moving linearly with
  the order level. The preceding source gives a growing exact modulus
  for their anchors. A separating integral pair anywhere in a bounded
  family's rational span suffices; uniform selection remains open.
tags: []
sources: []
id: L779
statement: |
  Let eta be an infinite binary source with a literal positive integer
  222/322 macro realization Z_t, using 0->222, 1->322, anchor z=y+1,
  actual individual depths, and one even shortcut step after each depth.
  Put S_j=sum_{i<j}eta_i, K_j=6j+S_j, E_j=9j+S_j, x=512/729,
  A_t=217-128Z_t, and
  beta_t=217(2^{E_t}-sum_{j=1}^t 3^{K_t-K_j}2^{E_j}).
  Then 2^{E_t}A_t=beta_t-128*3^{K_t}Z_0, and for t>=2,
  v_3(beta_t)=6+eta_{t-1}. At level r let d=2r and n=2r+1.
  Apply L778's centered matrix and integral pair lift to the shifted
  source eta_{t+j}, restoring its cumulative counts. For p in {3,4}
  let V_{r,t,p} be the rational span of the lifted pairs from integer
  kernel vectors of sup norm at most n^{4p}3^{pr}. There is R(Z_0)
  such that for all r>=R(Z_0), the functional
  I_t(Q,P)=729^d[A_t Q(x)-217P(x)] vanishes on V_{r,t,p}
  simultaneously for (p=4, 0<=t<=floor(r/4)) and
  (p=3, 0<=t<=r). No seed is assumed fixed across these tails.
  For any integral pair (Q,P) in V_{r,t,p}, set
  q*=729^d Q(x), p*=729^d P(x), and
  J_t=beta_t q*-217*2^{E_t}p*.
  Either q*=0 and p*!=0, or q*!=0 and
  v_3(J_t)<K_t+v_3(q*), implies I_t(Q,P)!=0, where v_3(0)=infinity.
  Thus existence of such pairs at unbounded r and eligible t>=2
  excludes the realizer. This existence is an additional hypothesis,
  not a conclusion. It is enough to certify an integral pair in the
  three-primary saturation of any bounded family defining V_{r,t,p}:
  if B is its joint (Q,P) coefficient matrix, Bc/3^e must be integral
  coefficientwise. No height bound on the separating combination is
  needed, since its nonzero functional transfers to an original bounded
  member. The residue test includes the sufficient test
  v_3(p*)!=6+eta_{t-1}+v_3(q*) when the evaluations are not both zero.
status: proved
tier: 0
depends_on: [L778]
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:17:38Z
---

# Moving-tail forcing and a source-only three-adic separator

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L779_moving_tail_weighted_separation/_proof|_proof]]: Literal macro composition determines the anchor modulo a growing power
of three. An explicit real growth bound pays for moving the tail.
Linearity transfers nonvanishing from a saturated combination to a
member whose integral height has already been bounded.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) proves the moving-tail consumer, its exact
three-adic source test, and the transfer from an integral combination.
It does not construct separators at unbounded levels. No independent
examination or Lean warrant is claimed.

**Dependency role.**
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778 supplies
the centered integral lift, its order and height bounds, and its additional
2-adic valuation]]. The anchor growth and preceding-source congruence
are derived explicitly here. No external theorem is a premise.

The fixed initial anchor Z_0 remains in the common eventual threshold.
The shifted anchors may grow with r: the proof pays for that growth,
rather than applying a fixed-seed limit to changing seeds. At budget
p=4 the shift may be any t up to r/4; the smaller p=3 box permits any
t up to r. L778's corresponding short-span codimensions remain below
r/16 and r/12. A large span need not contain a separator.

The preceding symbols determine beta_t and the modulus without knowing
Z_0. Equal valuations of the two evaluated polynomials need not defeat
this test: higher three-adic digits can separate them. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|arithmetic
investigation]] retains a literal finite-cylinder control demonstrating
this distinction, the coefficientwise saturation rule, and its limits.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence/_index|exact
arithmetic evidence]]. Finite tests check identities and construction
failures; the uniform moving-tail bound follows from the displayed
exponential comparisons, not from those tests.

## Roadmap

The stated implications are complete at author standing. The remaining
selection must find an eligible tail and a separating integral pair in
the rational span of its bounded family at unbounded levels. Saturating
coefficients does not enlarge that rational span. The arbitrary 222/322
exclusion and the broader P5/L528 composition remain open.
