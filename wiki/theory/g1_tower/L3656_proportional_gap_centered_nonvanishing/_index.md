---
name: theory/g1_tower/L3656_proportional_gap_centered_nonvanishing
desc: Uniform integer nonvanishing and complete raw norms for every centered grid.
tags: []
sources: []
id: L3656
statement: |
  For a=3 and eta in {1,-1}, extend L3650's original-bank affine
  reset sequence to all integer indices. Put
  A_m=1024(a/2)^(m(m+19)/2)2^(-G_m), where G_0=0 and
  G_(m+1)-G_m=ceil(3(m+11)/10), and let
  D_(n,s)(M)=det(y_(s+i+10j)(M)) for n>=1 and s in Z.
  Every complex root of D_(n,s), and of each of its nonconstant
  derivatives, has modulus less than 129/40.
  Therefore these polynomials are nonzero at every positive integer
  bank satisfying the first reset congruence.
  Moreover (5/24)^n product_(i<n) A_(s+11i) <= ||D_(n,s)||_1
  <= (473/192)^n product_(i<n) A_(s+11i).
status: proved
tier: 0
depends_on: [L3650]
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:52:51Z
---

# theory/g1_tower/L3656_proportional_gap_centered_nonvanishing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_proof|_proof]]: Rational tail bounds, Gaussian rescaling, root control and full coefficient norms.

***

Use the original-bank affine sequence of
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]],
extended rationally to every integer index, and write
$y_m=A_m(M+c_m)$ with $A_m>0$ at $a=3$.
Negative indices are auxiliary rational functions of the original bank,
not asserted orbit states. Set
$D_{n,s}(M)=\det(y_{s+i+10j}(M))_{0\le i,j<n}$.

**Standing.** Author-recorded all-order proof, tier 0.
The [proof](_proof.md) combines a finite exact rational certificate
with geometric tails and a diagonally dominant Gaussian matrix.
Its finite certificate is rebuilt by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|research evidence]].

**Consequence.** Under the hypothesis that the compatible dyadic bank
is one positive integer $M$, no exact cancellation formula is needed
to prove $D_{n,s}(M)\ne0$. A valuation lower bound can therefore be
used in an integer-exclusion argument. This does not prove that
$D_{n,s}(\rho)$ is unconditionally nonzero for the dyadic bank.

## Roadmap

The stated nonvanishing and norm bounds are proved at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/centered_grid|The centered construction still lacks a sufficient primitive height surplus]].
