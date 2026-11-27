---
name: theory/g1_tower/L3497_critical_h1_bounded_truncations
title: An H1 word with bounded primitive truncation gains
desc: |
  A parity-rounded critical-density tape has divergent real partial sums but every primitive single-truncation gain is below 128.
tags: []
sources: []
id: L3497
statement: |
  Set a=log2(3/2), d_j=4+floor(log2(j+1)), S_0=0, S_(j+1)=S_j+d_j,
  E_j=max{m in Z: m<=a S_j and m congruent to j modulo 2}, and
  g_j=E_(j+1)-E_j. The tape concatenating 1^d_j 0^g_j, j>=0, has positive
  odd g_j. With depth equal to remaining one-run length, discounted future
  maxima max_(h>=0)(3 depth(t+h)-2h) are finite and attained, and depths
  tend to infinity along their present-dominated times. Its word series
  has deposits f_(S_j)=2^E_j-2^E_(j-1) for j>=1 and zero elsewhere.
  The real partial sums F_n=sum_(k<=n)f_k(2/3)^k diverge. Nevertheless,
  if (b_n,c_n) is the primitive positive scaling of (3^n,3^n F_n) and
  alpha=-f(2/3) in Z_2, then
  2^v2(b_n alpha+c_n)/(|b_n|+|c_n|)<128 for every n>=0.
  No positive integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# An H1 word with bounded primitive truncation gains

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3497_critical_h1_bounded_truncations/_proof|_proof]]: Complete critical-density construction and uniform truncation bound.

***

The [proof](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/_index|full coefficient construction]] explains its role
in the conditional L527 argument. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/_index|exact evidence]]
reconstructs the finite witnesses and controls; it does not prove a cofinal
H1 supply theorem.

The [[theory/g1_tower/L3499_critical_word_integer_exclusion/_index|critical depth-shift exclusion]]
proves that this formal tape, and every integer depth shift of its
balanced construction, has no positive integer realizer. This does not
alter its role as a counterexample to unbounded single-truncation gain.

**Verification record.** The derivation and computational checks are
 author-recorded. Infinite conclusions rest on the mathematical proof.

## Roadmap

The stated theorem is proved at the recorded standing. The linked research
retains the separate open problem of economical certificates on arbitrary H1 words.
