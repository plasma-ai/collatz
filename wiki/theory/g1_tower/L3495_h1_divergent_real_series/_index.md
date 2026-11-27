---
name: theory/g1_tower/L3495_h1_divergent_real_series
title: An H1 formal word can have a divergent real word series
desc: |
  An explicit all-zero-filler family has tending pd depths while its real defining terms grow without bound.
tags: []
sources: []
id: L3495
statement: |
  Let the infinite parity tape concatenate 1^(4s)0^(g_s),
  g_s=1+6s-2 ceil(sqrt(s)), for s>=1. Let d_t be the remaining length of the
  one-run at position t, zero on a zero, and call t pd when
  3d_(t+j)-2j<=3d_t for all j>=0. Discounted future maxima are finite and attained,
  and d_t tends to infinity along pd times. For its actual word coefficients
  f_n=2^E_n-2^E_(n-1), with E_n the number of earlier zeros and E_-1=0,
  the real series sum_n f_n(2/3)^n diverges; indeed a subsequence of its terms
  tends to positive infinity. No single positive integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# An H1 formal word can have a divergent real word series

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3495_h1_divergent_real_series/_proof|_proof]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [proof](_proof.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated finite or conditional result is proved at the recorded standing. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
