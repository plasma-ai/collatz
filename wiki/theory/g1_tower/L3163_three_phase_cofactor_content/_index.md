---
name: theory/g1_tower/L3163_three_phase_cofactor_content
desc: |
  An exact ordinary-norm formula and a reduced-neighbor upper divisor for the three-phase normalized affine determinant.
tags: []
sources: []
id: L3163
statement: |
  For n>=2, d_j=1+ceil(j/3), g_j=1, use L3162's reset coordinates and
  u_l=E_(3l)/3^S_(3l). Let H_n(X)=det(X+u_(i+j))_(i,j<n), let P_n
  be its primitive integer normalization, D_n=n(n-1)(4n+5)/2, and let
  G_n be the odd part of the coefficient gcd of 3^D_n H_n. For
  m=n-1, put delta_l=u_(l+1)-u_l, J_m=det(delta_(i+j))_(i,j<m),
  Q_m=product_(k=1..m-1)(3^k-2^k)^(m-k), Q_0=1,
  N_m=the positive odd part of the numerator of J_m in lowest terms,
  and C_m=gcd(N_m/Q_m,N_(m+1)/Q_(m+1)). Then Q_m divides G_n
  and N_m, and R_n=G_n/Q_m divides
  product_(k=1..m)(3^k-2^k) times C_m^2. Moreover, for n>=3,
  log2 ||P_n||_1 = log2(3)(n^3/3+4n^2-7n/3-2)-log2 R_n+O(n),
  with two-sided explicit error bounds in the proof, whereas
  v2(P_n(rho))=(9/2)(n-1)(n+2). Consequently a cofinal unbounded
  primitive margin for this family requires limsup log2 R_n/n^3 =
  log2(3)/3; the upper inequality follows from the positive integer norm.
  At this cubic rate the lower-order terms remain decisive. The bound
  limsup log2 C_m/m^3 < log2(3)/6 excludes this particular family as
  a cofinal supplier. Neither arithmetic rate is asserted.
status: proved
tier: 0
depends_on: [L3162]
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T08:46:58Z
---

# theory/g1_tower/L3163_three_phase_cofactor_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3163_three_phase_cofactor_content/_proof|_proof]]: An exact ordinary-norm formula and a reduced-neighbor upper divisor for the three-phase normalized affine determinant.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
is not independently reviewed or formally verified. The finite exact checks
exercise the formulas and their controls; no asymptotic conclusion is inferred
from a finite table.

**Dependency role.** [[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162 supplies exact primitive valuation and minimal odd-denominator normalization]].
The remaining calculation controls the real size of both coefficients and
separates the full numeric coefficient gcd from its known Vandermonde divisor.

**Scope.** This is a conditional rate test for one affine family. It neither
proves nor refutes L1467, whose determinants are different, or L527.
The arithmetic rate of R_n or C_m remains open. Reduced neighbors are
not always coprime: the evidence gives C_7=2059.

**How to verify.** Read the proof and run the common
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/_index|exact evidence for the normalized-tail constructions]]
from the repository root as documented there. It includes both positive and
negative controls and retains the same original bank throughout.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target sketch]] keeps primitive-content growth,
cofinal selection, and arbitrary-H1 coverage separate from this proposition.
