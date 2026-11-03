---
name: theory/g1_tower/L858_short_binary_contact_small_poles
desc: |
  An exact family has degree h, maximal binary contact 2h, and a
  negative pole tending exponentially to zero, while the geometric
  mean of its pole radii tends to one half.
tags: []
sources: []
id: L858
statement: |
  Define b_0=1, b_1=2, b_2=4 and
  b_j=2b_(j-1)+2b_(j-2) for j>=3.
  For every integer m>=1 put h=2m+2,
  u_h=sum_(j=1)^(h-2)(-1)^j b_j,
  A_h(z)=1-sum_(i=1)^m 2^i z^(2i)-2^m z^(2m+1),
  T_h=2^(3m+1), and
  Q_h(z)=1+u_h z+sum_(j=2)^h (-1)^(j+1)2^(j-1)b_(h-j)z^j.
  Then P_h=(A_h Q_h-T_h z^(2h-1))/(1-2z) is in Z[z],
  deg P_h<=h-1, deg Q_h=h, P_h(0)=Q_h(0)=1,
  and gcd(P_h,Q_h)=1. The first 2h Taylor coefficients of
  P_h/Q_h have c_0=1 and adjacent ratios 2^epsilon_i for
  the bit word (10)^m 0 1^(h-1) 0. The next ratio is
  2+u_h>2, so this binary contact is maximal.
  Q_h has exactly one negative real zero -r_h, with
  0<r_h<min(1/4,2^(3-h)), and
  (product_(Q_h(zeta)=0)|zeta|)^(1/h)=2^(-1+1/h),
  with roots counted with multiplicity.
status: proved
tier: 0
lean: Collatz.L858.claim
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T05:14:21Z
---

# theory/g1_tower/L858_short_binary_contact_small_poles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L858_short_binary_contact_small_poles/_proof|_proof]]: A reciprocal-polynomial construction gives exact degree cancellation,
coprimality, maximal binary contact, and an exponentially small
negative pole without meeting logarithmic contact asymptotically.

***

## Significance

Binary contact of length twice the reduced degree does not keep poles
away from zero. The pole product can remain near its natural scale
while one pole becomes extremely small. This distinguishes product
control from individual-pole control within exact binary models.

The family does not refute the eventual logarithmic-contact hypothesis
in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/_index|whole-plateau route]].
Here $K=2\delta$, so
$K\ge(\delta/8)\log_2\delta$ holds exactly when
$\delta\le2^{16}$. The asymptotic family fails that required hypothesis.

## How to verify

Read [_proof.md](_proof.md), including the polynomial degree cancellation,
the coprimality identity, the two last coefficients, and the real-root
sign argument. The route's
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence/_index|exact finite controls]]
reconstruct selected pairs by rational linear algebra and compare them
with the formulas. The infinite conclusion rests on the proof.

## Current standing

Proved, tier 0: an author-recorded construction by Plasma AI. The
declaration named in the `lean:` field, `Collatz.L858.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and no independent review is retained, so the tier stays 0 as
recorded. This is not an asymptotic counterexample to the
logarithmic-contact statement or a resolution of L527.

## Roadmap

The stated construction is complete. Increasing contact relative to
the reduced degree, while preserving a bad pole, remains an open
obligation of the linked route.
