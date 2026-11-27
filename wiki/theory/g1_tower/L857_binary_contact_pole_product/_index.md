---
name: theory/g1_tower/L857_binary_contact_pole_product
desc: |
  Binary-ratio contact bounds the geometric mean of the poles of a
  reduced rational function. If all poles have one modulus, this gives
  the eventual quarter-radius gap at logarithmic contact.
tags: []
sources: []
id: L857
statement: |
  Let P,Q in Z[z] be coprime, Q(0)!=0, h=deg Q>=1,
  p=deg P, t=max(0,p-h+1), and K>=t+2h an integer.
  Suppose c_0=1, c_(i+1)/c_i in {1,2} for 0<=i<K-1,
  and Q(z) sum_(i=0)^(K-1)c_i z^i-P(z)=0 modulo z^K.
  Put m=K-t-2h+1 and eta=(h-1+log_2 h)/(2m).
  If zeta_1,...,zeta_h are the zeros of Q, counted with
  multiplicity, then
  2^(-1-eta)<=(product_(j=1)^h |zeta_j|)^(1/h)<=2^eta.
  In particular, if all these zeros have the same modulus,
  delta=max(p,h)>=2^24 and K>=(delta/8)log_2 delta,
  then each zero has modulus greater than 1/4+delta^(-1/4).
status: proved
tier: 0
lean: Collatz.L857.claim
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L857_binary_contact_pole_product

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L857_binary_contact_pole_product/_proof|_proof]]: Exact Hankel determinant propagation, dyadic row divisibility, and
the same-modulus consequence of the resulting pole-product bound.

***

## Significance

The bound uses exact integer divisibility in consecutive Hankel
matrices. It survives cancellation before the degree is measured and
allows a polynomial transient in the rational function. Repeated poles
are included.

The hypothesis that all poles have one modulus is essential to the
stated individual-pole consequence. A product bound allows different
pole moduli to compensate. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/_index|whole-plateau pole route]]
uses this distinction to exclude periodic multiplicative constructions
and the corresponding exceptional-model subclass. The general pole
separation hypothesis remains open; this result does not settle L527.

## How to verify

Read [_proof.md](_proof.md). The essential steps are nonsingularity
after the numerator transient, the exact companion determinant, and
row divisibility by the first binary coefficient in that row.
The proof is analytic and algebraic; no finite computation is a premise.

## Current standing

Proved, tier 0: an author-recorded proof by Plasma AI. The declaration
named in the `lean:` field, `Collatz.L857.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and no other independent review is asserted, so the tier
stays as recorded (tier 0). The general individual-pole statement is
outside the claim's conclusion.

## Roadmap

The stated product bound and its same-modulus consequence are complete.
Individual control for poles of different moduli remains an obligation
of the linked research route.
