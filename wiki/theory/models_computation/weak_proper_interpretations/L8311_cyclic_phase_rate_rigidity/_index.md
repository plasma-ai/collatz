---
name: theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity
desc: "Phase-compatible multiplication-three cycles exclude every common cyclic weighted-permutation linear digit pair with a positive-definite quadratic readout."
tags: []
sources: []
id: L8311
statement: |
  Let d>=1 and A_b e_j=a_(b,j)e_(j+1 mod d), with every real
  a_(b,j) nonzero. For every seed s and positive-definite q,
  X(1)=s, X(2m+b)=A_b X(m), W(n)=floor(log_2 n)+q(X(n))
  fails a positive shortcut 3x+1 edge with start n>=3.
  The algebraic intermediate statement is the following.
  Suppose r=(product_j |a_(0,j)|)^(1/d)>1.
  For a p-bit word u, let P_u be its digit product, read from
  most significant to least significant bit. Put R_p(a)=
  max(1,rho(P_u)) for the p-bit word of value a. Suppose for
  every sufficiently large p=2d(3N+1), with D=2^p-1 and
  t=v_3(D), R_p(a)=R_p(3a mod D) whenever 0<a<D,
  3^t divides a, and 3a mod D is nonzero. Then
  |a_(1,j)|=|a_(0,j)| for every j. Consequently a common
  positive diagonal change of coordinates makes both A_b/r
  orthogonal signed cyclic permutation matrices.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:10:16Z
---

# theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity/_proof|_proof]]: Sparse recurrent binary words force equality of two cyclic orbit polytopes, whose vertex equation has no nonzero root-of-unity mode.

***

The [proof](_proof.md) uses sparse words, bounded bottom carry
corrections and a finite-dimensional support function. It needs no
normality or equidistribution of a multiplicative orbit. The even
lengths include every cyclic matrix phase, while their denominators
have a fixed power of three.

**Standing.** Author-recorded, tier 0; no independent examination.
The proof is noncomputational. For this class it derives the
required rate equality directly from actual prefix support and
positive definiteness. It does not infer whole-space visibility
for other representations; the general qualifications in
[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_index|periodic transport]] remain in force.
Different digit permutations, affine translations, general matrix
blocks and singular quadratic readouts are not classified here.

## Roadmap

This resolves the
[[research/models_computation/weak_proper_interpretations/necklace_boundaries|phase-complete even-period repair]] for a common weighted cyclic
permutation. Extending the phase argument to arbitrary matrix
semigroups remains open. It supplies no weak proper construction
and no proof of boundedness of every integer orbit.
