---
name: theory/g1_tower/L1464_three_phase_hankel_valuation
desc: |
  An exact dyadic valuation and nonvanishing law for all-reset three-phase
  Hankel determinants; finite primitive certificates retain one integer.
tags: []
sources: []
id: L1464
statement: |
  Fix d>=1, q=3/2, z=2^(d+1)/3^d, and phi(j)=3a(a+1)/2+r(a+1)
  for j=3a+r, 0<=r<3. Let F(z)=sum_(l>=0) z^l q^(-phi(l)) in Q_2,
  rho=-3^(-d)F(z), and v_j(M)=q^phi(j)(-3^d M-sum_(l=0)^j z^l q^(-phi(l)))
  for j>=0. Extend by v_j=q^ceil(j/3) v_(j-1)-z^j for every integer j.
  For n=7b>0 and integer a>=-n/4 let D_(n,a)(M)=det(v_(i+j+a)(M))_(0<=i,j<n).
  Let k_0,...,k_(n-1) be the sorted multiset of k=1,...,3b, with
  multiplicity 3 when 3 does not divide k and 1 otherwise. Then
  v2(D_(n,a)(rho))=(d+1)n(n+a)+sum_(i=0)^(n-1)[(d+1)(k_i-1)+phi(k_i)
   -(2/3)1_(3 does not divide k_i)+(2(n-1-i)+a)k_i/3], a finite integer.
  In particular D_(n,a)(rho) is nonzero, and v2(D_(n,0)(rho))/n^3 ->17/294.
  Let P_(n,a) be the primitive integer polynomial obtained by clearing
  rational denominators and dividing full coefficient content. Write
  V=v2(P_(n,a)(rho)) and H=bit_length(sum |coefficients P_(n,a)|).
  If one positive integer M realizes the entire g=1 tape d_j=d+ceil(j/3),
  then P_(n,a)(M) is nonzero, and 2^V<=M^degree(P_(n,a))*||P_(n,a)||_1.
  For d=1,n=70,a=0 the exact degree,H,V are 70,104347,109250, so this
  one finite certificate forces M>2^70. [map: shortcut T for the tape]
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1464_three_phase_hankel_valuation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1464_three_phase_hankel_valuation/_proof|_proof]]: A three-phase Fourier moment expansion has seven nodes per packet block,
with a unique least determinant term at orders divisible by seven.

[[theory/g1_tower/L1464_three_phase_hankel_valuation/evidence/_index|evidence/]]: Exact primitive Hankel certificates, generic coefficient gcds, sparse
operator identities and rational deficit bounds for L1464-L1466.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
valuation by a unique least term of a convergent moment expansion.
It excludes a zero at the compatible seed; no claim about unrelated
positive integer roots is needed. The [exact evidence](evidence/_index.md)
recomputes the finite certificates and checks valuations by modular seed
evaluation independently of the spectral formula.

[[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 supplies polynomial content divisors]] and
[[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466 identifies the remaining size deficit]] address the norm
obligation. [[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467 states the open primitive-margin supplier]] is
not a consequence of the finite table. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|whole-target context]] retains arbitrary
H1 tapes, including shallow bursts, outside this special schedule.

## Roadmap

The valuation and seed-nonvanishing statements are closed at author standing.
An unbounded primitive margin per degree is still required even on this
three-phase family.
