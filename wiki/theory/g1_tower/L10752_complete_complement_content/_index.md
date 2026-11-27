---
name: theory/g1_tower/L10752_complete_complement_content
desc: Balanced complement periods have an exact specialized gcd, and an adjacent swap admits an all-order resultant bound.
tags: []
sources: []
id: L10752
statement: |
  Let U>0 be odd, V>0 even, gcd(U,V)=1, and C_1,Cbar_1 be integers.
  Define C_(j+1)=U^(2^(j-1))*C_j+V^(2^(j-1))*Cbar_j and the
  complemented recurrence by swapping C and Cbar. Put Sigma=C_1+Cbar_1,
  Xi=C_1-Cbar_1. For k>=2 put h=2^(k-2), G=(U^h-V^h)/(U-V),
  L=U^h+V^h and D=U^(2h)-V^(2h). Then the complete integer gcd is
  gcd(C_k,D)=G*gcd(Sigma,U-V)*gcd(Xi,L), also for Cbar_k.
  Set F_h(U,V)=U^(h-1)-product_(i=0..k-3)(U^(2^i)-V^(2^i)).
  For C'_k=C_k-U^(2h-1)*Xi, the complete gcd is
  gcd(C'_k,D)=gcd(h*Sigma-Xi,U-V)*gcd(Xi,G)*gcd(Xi*F_h,L).
  The complemented modification reverses Xi in the first factor.
  For h=2^t>=2 put f_h(x)=x^(h-1)-product_(i<t)(x^(2^i)-1) and
  R_h=abs(Res(f_h,x^h+1)). Then R_h is a positive integer,
  gcd(F_h(U,V),U^h+V^h) divides R_h, and
  ln(R_h)<=h*(2*ln(2)+sqrt(5*log_2(h))).
  For shortcut blocks O^d E O E^g with g in {2,3}, a in {3,5},
  eta in {1,-1}, put u=a^(d+1), v=2^(d+4), U=u^2,V=2v^2,
  Sigma=(2a+40)u+(3a+52)v, Xi=-16u+(4-a)v, d>=1.
  The removed common sign and power of two do not affect gcds with D.
  Write M_3=3^(d+1)-2^d, M_5=5^(d+1)+2^d. Then
  gcd(Sigma,U-V) divides 511 and gcd(Xi,L)=gcd(M_a,2^(9h)+1).
  In particular, for k>=3 the complete single-swap content is at most
  511*(h^2+6h+1)*M_a*R_h. At a=3 the 511 factor requires the actual
  roots u/v=4 mod 7 or u/v=32 mod 73. All assertions retain prime powers.
  No integer-orbit, arbitrary-gap or H1 source-irrationality conclusion
  is asserted by this arithmetic theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:14:38Z
---

# theory/g1_tower/L10752_complete_complement_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10752_complete_complement_content/_proof|_proof]]: Sum and difference recurrences give the complete gcd; a finite moment argument bounds the new resultant after a swap.

[[theory/g1_tower/L10752_complete_complement_content/evidence/_index|evidence/]]: Exact full-gcd, adjacent-swap, specialized-root and resultant checks for balanced complement periods.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
separates the formal complement divisor from the complete specialized gcd.
It derives an all-order resultant estimate from a finite moment argument.
The [evidence](evidence/_index.md) checks the complete gcds and their
specialized multiplicities, including the adjacent-swap control.
No independent verification or Lean proof is asserted.

The two affine symbols are whole shortcut blocks with two possible
even-gap lengths. They are distinct from the nonlinear three-phase
moment family, the normalized affine-tail determinant family, and the
positive-quadratic constructions. In particular, this theorem neither
supplies the missing higher jets in L3051 nor removes the C_7=2059
neighbor defect in L3163.

[[theory/g1_tower/L10753_periodic_h1_source_calibration/_index|The logarithmic-depth calibration uses the full gcd to prove two fixed-source suppliers and tests its failure after a swap]].
The [source-selection continuation](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/periodic_completions.md)
states the unresolved transfer to arbitrary H1.

## Roadmap

The stated complete-content identities and resultant bound are closed
at author standing. Availability of favorable content on a source-selected
sequence of arbitrary H1 words remains open.
