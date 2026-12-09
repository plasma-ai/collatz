---
name: theory/g1_tower/L3339_primitive_affine_value_class
desc: |
  Odd saturation preserves primitive certificates; cofinal affine gain in the first dyadic value class is equivalent to irrationality of the compatible bank.
tags: []
sources: []
id: L3339
statement: |
  Let rho in Z_2 and L_j(X)=a_j X+b_j in Z[X] have odd a_j and
  finite T_j=v2(L_j(rho)), with T_0=0 and T_j strictly increasing
  and strictly discretely convex. Let U_n be the integer span of
  product_(i<n) L_(i+pi(i))(X), n>=3. Put
  w_k=(n-k)T_(n-k-1) for k<n, w_n=0, and
  J_n={Q in Z[X], deg Q<=n: v2(D_k Q(rho))>=w_k for every k},
  where D_k denotes the kth Hasse derivative.
  Then J_n is the odd saturation of U_n: Q belongs to J_n iff
  tQ belongs to U_n for some odd positive integer t. Such a lift
  preserves the full primitive polynomial and v2 of its coefficient
  content. There are cofinal n and degree-one Q_n in U_n with
  v2(Q_n(rho))=w_0, and, for their primitive polynomials P_n,
  (v2(P_n(rho))-log2||P_n||_1)/n tending to infinity,
  if and only if rho is irrational over Q. The same equivalence
  holds with U_n replaced by J_n. More precisely, the degree-at-most-one
  slice of J_n is 2^w_1 times {AX+B: v2(A rho+B)>=h_n},
  where h_n=w_0-w_1. For any rho in Z_2 and integer h>=0, if psi(h) is h minus
  the logarithm of the least coefficient 1-norm of an affine polynomial
  with valuation exactly h at rho, then psi(h) tends to infinity
  iff rho is irrational. [map: primitive polynomial supplier; no
  irrationality of a reset bank is asserted]
status: proved
tier: 0
depends_on: [L3337]
created: 2026-10-26T13:45:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g1_tower/L3339_primitive_affine_value_class

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3339_primitive_affine_value_class/_proof|_proof]]: The dyadic localization permits odd lifting; the affine slice is a congruence lattice whose nonzero value classes detect irrationality.

[[theory/g1_tower/L3339_primitive_affine_value_class/evidence/_index|evidence/]]: Exact affine slices, odd lifts, finite pigeonhole approximants and rational nonzero-value controls.

***

**Standing.** Author-recorded proof, not independently reviewed. The
[proof](_proof.md) derives odd saturation and the exact affine slice,
then uses a direct pigeonhole construction. The
[evidence](evidence/_index.md) checks finite constructions and rational
controls; no finite table asserts irrationality.

The [[theory/g1_tower/L3337_unweighted_term_jet_index/_index|exact dyadic jet ideal]]
therefore contains the entire qualitative irrationality question for
this cofinal affine supplier. An ordinary rank or index calculation
cannot supply the missing conclusion. The exact value class does
supply nonvanishing once a polynomial in it is constructed.

The [[theory/g1_tower/L3338_reset_term_lattice_propagation/_index|all-order propagation of other prime indices]]
does not impose an extra primitive-direction restriction: an odd
lift is removed by complete coefficient-gcd division. Its size matters
for an unnormalized lattice, while this primitive projection removes
it exactly. This assertion concerns the full integer span of products;
it does not identify that span with any one prescribed determinant.

For [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], one positive
integer must still realize the full tape. This proposition neither
asserts irrationality for a formal H1 bank nor makes that assertion an
independently confirmed weaker keystone. Its algebra transports to the odd
multiplier and sign controls.

The finite nonzero-value requirement matters. A rational bank with an
inadmissible integer root can be excluded by its exact linear relation
even though the value-class criterion fails. This proposition does not
identify its criterion with the more general pair-or-root supplier.

## Roadmap

The equivalence is closed at author standing. A reset-specific input
that proves the required height or irrationality remains open.
