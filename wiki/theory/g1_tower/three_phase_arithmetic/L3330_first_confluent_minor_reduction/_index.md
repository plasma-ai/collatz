---
name: theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction
desc: The first confluent determinant reduces to a homogeneous finite minor at the selected root; prime multiplicities remain separate.
tags: []
sources: []
id: L3330
statement: |
  Use the three-phase moments w_j(q,X), p_j, and W_n with d>=1 and
  eta in {1,-1}. Let K be an algebraically closed field of characteristic
  zero or p>=5, let q_0 have order m with m nonzero in K, and put
  H=3m, epsilon=(-1)^(m+1), z=2^H. Assume z!=epsilon.
  Write h_j=q_0^p_j and w_j(q_0,X)=(X-eta kappa)h_j-eta 2^j b_j,
  where b_j is H-periodic and kappa=1-b_0. Assume that the H
  homogeneous Fourier weights and the H particular Fourier weights
  are all nonzero. For 0<=k<=H, n=2H+k, form J_n with rows
  w_(i+j)(q_0,X) for i<2H and F_0 partial_q w_(i+j)(q_0,X)
  for i>=2H, where F_0=(1-epsilon B^H)(1-z B^H) has fixed
  coefficients and B shifts the sequence index backwards. Then
  det J_n(X)=u_k (X-eta kappa)^(H+k) L_k(q_0), with u_k in K
  nonzero and L_k(q)=det(q^p_(i+j))_(0<=i,j<k), L_0=1.
  For a rational specialization q=a/2, an odd prime p>=5 not dividing
  a, and m=ord_p(a/2) satisfying these hypotheses, put
  s=v_p(Phi_m(a,2)). The p-content of W_(6m+k)(a/2,X) equals
  ks when L_k(a/2) is a p-unit and is at least ks+1 otherwise.
  No upper bound is asserted in the latter case. At a=3,m=7,
  gcd(3^7-2^7,F(2^7))=1 for the zero-order support polynomial F
  of L3051, while L_7(16)=0 modulo 29 and L_7(37)!=0 modulo 71.
  [formal moments; selected-root first jet only; no orbit exclusion]
status: proved
tier: 0
depends_on: [L1465, L3051]
created: 2026-10-26T14:35:30Z
updated: 2026-10-26T14:35:30Z
---

# theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction

[[theory/g1_tower/three_phase_arithmetic/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/_proof|_proof]]: A fixed annihilator removes the particular first jet, and a confluent Vandermonde expansion leaves the homogeneous finite minor.

[[theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/evidence/_index|evidence/]]: Exact small homogeneous minors, formal-variable first-confluent determinants, sign controls and the zero-order support comparison.

***

**Standing.** Author-recorded proof, not independently reviewed. The
[proof](_proof.md) retains the formal variable and the particular chosen
root. The [evidence](evidence/_index.md) checks formal polynomial
determinants, both signs, and a multiplier-five control.

The [[theory/g1_tower/three_phase_arithmetic/moments|common moment convention]]
fixes the polynomial family and its bank substitution. The
[[theory/g1_tower/L1465_three_phase_hankel_content/_index|generic cyclotomic lower divisor]]
converts the reduced leading coefficient into a specialized content
statement. The
[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_index|zero-order Fourier support polynomial]]
supplies the comparison, not a classification of this new support.

The selected-root calculation explains the
[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_index|order-49 defect with no missing zero-order mode]].
The reduction does not bound its further jets or the weighted sum of such
defects over primes. In particular, counting possible primes cannot bound
their contribution to the complete integer coefficient gcd.

## Roadmap

The first-confluent identity is closed at author standing. Upper bounds
for its specialized prime weights, higher jets, and all-order primitive
size remain open. This is not the mixed-grid family of L3335 or the
normalized affine family of L3163.
