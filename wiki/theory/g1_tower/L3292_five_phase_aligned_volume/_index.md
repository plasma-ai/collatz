---
name: theory/g1_tower/L3292_five_phase_aligned_volume
desc: |
  Retaining real tail minors gives a positive cubic mean-height saving
  for the full-rank unpadded five-phase aligned lattice.
tags: []
sources: []
id: L3292
statement: |
  Use the mixed-grid polynomials and lower alignment of L3291 with
  multiplier c=3, any fixed h,d>=1, either sign, and shifts 0,...,n.
  Let B_n be the integer coefficient matrix of S_0,...,S_n, V=E_n+R(n,n),
  and L=log2(3). Then
  |det B_n|<=2^((n+1)V-delta_h n^4+o_(h,d)(n^4)), where
  delta_h=1/6+7/(12h)+L(8h^2+20h+13)/(48h(h+1))
  -(L-1)(3h^2+10h+8)/(24h)+L/(4 pi^2).
  In particular delta_5=167/120-(1283/1440)L+L/(4 pi^2)>13/3600.
  For h=5 and all sufficiently large multiples n of five, Lambda_n
  contains two independent integer polynomials Q_1,Q_2 satisfying
  max_i log2||Q_i||_1<=V-(delta_5/2)n^3.
  They obey the uniform Hasse bounds of L3291. No assertion about
  their common gcd, squarefreeness, or nonzero value at rho is made.
status: proved
tier: 0
depends_on: [L3291, L3164]
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3292_five_phase_aligned_volume

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3292_five_phase_aligned_volume/_proof|_proof]]: Cyclotomic and multiplier-prime content combine with real tail-minor
decay and an ordered coefficient assignment to save aligned volume.

[[theory/g1_tower/L3292_five_phase_aligned_volume/evidence/_index|evidence/]]: Rebuilt content divisors, exact aligned LLL transformations and
derivative-action denominators preserve the finite slow-ramp tests.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
two coefficient-content lower divisors and a real-tail estimate, then
uses [[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|L3291's rank theorem]]
and [[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|L3164's two-vector count]].
It does not use L3164's squarefree-pencil conclusion: that would require
the additional common-factor hypothesis. The
[evidence](evidence/_index.md) checks finite content divisibility,
the exact rational positive-margin comparison, and actual aligned bases.
No independent review is recorded.

The real and dyadic values of the bank series are used separately. The
real translation bounds coefficient volume and the dyadic translation
certifies precision and rank; neither identifies those two limits.
Keeping the tail determinant is essential to the positive h=5 estimate.
A negative estimate obtained by discarding it is not an upper bound on
what the construction can achieve.

**Controls and integrality.** At multiplier five the same estimate has
negative delta_5, so it gives no such positive saving. Sign transport
preserves norms and content. Constant-depth cycles do not satisfy an
unbounded ramp. No root or multiplicity is removed by scalar primitive
normalization. The closing step would still need a nonzero integer value
or derivative at one fixed positive integer, after any prefix transport.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|slow-ramp argument]]
records the remaining common-factor escape or short-spanning-basis
problem. The theorem concerns a necessary regular case; it does not
select such windows in an arbitrary H1 orbit or settle L527.
