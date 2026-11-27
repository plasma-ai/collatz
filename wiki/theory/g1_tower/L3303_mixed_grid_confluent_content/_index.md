---
name: theory/g1_tower/L3303_mixed_grid_confluent_content
desc: |
  Confluent row and column ranks give a cyclotomic content divisor
  for every fixed-phase mixed-grid determinant.
tags: []
sources: []
id: L3303
statement: |
  Fix h,d,n>=1 and a>=0. Put phi_h(hb+s)=hb(b+1)/2+s(b+1),
  0<=s<h, p_j=dj+phi_h(j), and
  w_j(q,X)=q^p_j X-eta sum_(l=0)^j 2^l q^(p_j-p_l),
  where eta is 1 or -1. Let Z_(n,a)(q,X)=det(w_(a+i+hj)(q,X))
  for 0<=i,j<n. For m>=1 define
  e_(m,h)(n)=sum_(k>=1)[n-m(2k-floor(k/(h+1)))]_+.
  Then product_(m>=1) Phi_m(q)^e_(m,h)(n) divides Z_(n,a)(q,X)
  in Z[q,X]. Its degree is C_h n^3+o_h(n^3), where
  C_h=pi^(-2) sum_(k>=1)(2k-floor(k/(h+1)))^(-2).
  For every fixed odd c>=3, with E=sum_(i<n)p_(a+(h+1)i),
  product_(m>=1) Phi_m(c,2)^e_(m,h)(n) divides the full coefficient
  gcd of the integer polynomial 2^E Z_(n,a)(c/2,-c^d M).
  This odd divisor has binary logarithm C_h log2(c)n^3+o_(h,c)(n^3).
  Here Phi_m(c,2) is the homogeneous cyclotomic value. These are
  lower divisors, not upper bounds on full specialization content.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:35:00Z
updated: 2026-10-27T14:36:52Z
---

# theory/g1_tower/L3303_mixed_grid_confluent_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3303_mixed_grid_confluent_content/_proof|_proof]]: At a root of unity, homogeneous columns have m phases and the
particular solution has hm row phases but only m column phases.

[[theory/g1_tower/L3303_mixed_grid_confluent_content/evidence/_index|evidence/]]: Complete generic coefficient gcds test the confluent divisor on
varied finite phase, depth, sign and shift parameters.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not
independently reviewed. The [evidence](evidence/_index.md) reconstructs
complete generic coefficient gcds on a finite domain; it does not
establish the all-order statement by extrapolation.

The first term k=1 recovers the divisor with exponent [n-2m]_+ used in
[[theory/g1_tower/L3292_five_phase_aligned_volume/_index|L3292's mixed-grid volume argument]].
The remaining terms retain higher-order rank loss at the same root of
unity. At h=4,n=12 the lower multiplicities for m=1,...,5 are
32,12,6,4,2; the full generic gcd has multiplicities 35,12,6,4,2.
Equality with the full gcd is not asserted at other parameters.

This strengthens a content ingredient in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|slow-ramp supplier sketch]].
It proves neither a short escaping polynomial nor a supplier for
irregular H1 words. The fixed three-phase exclusion is already
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|provided by L3335's same-bank mixed grid]].
L3002 and L1467 concern other specified families and remain open.

**Controls.** The divisor holds for both signs and for c=5. An integer
exclusion still requires exact nonvanishing at the compatible bank and
a favorable ordinary-height comparison. No root or multiplicity is removed.

## Roadmap

The stated divisibility and asymptotics are closed at author standing.
Arithmetic escape and irregular-word transfer remain open in the
linked slow-ramp sketch.
