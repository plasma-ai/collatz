---
name: theory/models_computation/L11207_polynomial_quadratic_kernel
title: "Polynomial kernels for the complete quadratic source"
desc: "A maximal-minor degree bound gives short integral polynomial relations and an explicit complete specialization price."
tags: []
sources: []
id: L11207
statement: |
  Use L11178's binary quadratic source and write h_k=z0^k*w_k,
  q0=1024/6561, z0=2^38/3^27. For n>=1, d>=n+1, J>=0, set
  K_(t,j)(Q)=Q^(tj)w_(J+t+j), 0<=t<n, 0<=j<=d, k=d+1-n,
  C(j)=j(j-1)/2 and A_n=n(n-1)(n-2)/6. If delta_i are the
  row degrees of a reduced Q[Q]-basis of ker K, then
  sum delta_i<=d*C(n)-2*A_n, and the dimension of its degree-D
  part is sum_i max(D-delta_i+1,0)>=k(D+1)-d*C(n)+2*A_n.
  At d=ceil(3n/2), J=floor(9n/4), D=ceil(21n^2/25),
  N=(d+1)(D+1), B=2^[7(J+n+d)+34], there is a nonzero
  P in Z[Q]^(d+1) of degree at most D, K*P=0,
  with coefficient supremum at most (3*N*B)^377 and P(q0)!=0.
  For any such integral polynomial relation of degree at most D and
  coefficient supremum H, lambda_j=2^(38d)*6561^D*z0^(-j)*P_j(q0)
  is an integral vector in L11178's Gamma and satisfies
  max_j|q0^(-C(j)-Jj)*lambda_j|
  <=H*6561^D*3^(27d)*q0^(-C(d)-Jd)/(1-q0).
  No useful binary coordinate or nonzero source value is asserted.
status: proved
tier: 0
lean: Collatz.L11207.claim
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Polynomial kernels for the complete quadratic source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11207_polynomial_quadratic_kernel/_proof|_proof]]: A maximal-minor degree bound gives short integral polynomial relations and an explicit complete specialization price.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L11207.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0). The Lean
statement is stated over the source definitions of L11178.

The [proof](_proof.md) uses
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete two-component source and its rational normalization]].
The coefficient bound has bit length O(n+log(n+1)), uniformly over binary tapes.
It is homogeneous: P(q0) nonzero does not ensure that either original
coefficient or the value at the original is nonzero.

The [[theory/models_computation/L11208_polynomial_specialization/_index|specialization quotient]]
identifies the coefficient directions lost at q0. The
[[theory/models_computation/L11209_polynomial_value_consumer/_index|conditional value consumer]]
still requires a useful actual binary direction.

## Roadmap

The degree, coefficient and specialization bounds are complete as author
arguments. The
[[theory/models_computation/L11210_useful_polynomial_selection/_index|inhomogeneous selection bound]]
remains open; extra homogeneous dimension is not that input.
