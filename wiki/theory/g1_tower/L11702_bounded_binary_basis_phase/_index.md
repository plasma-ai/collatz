---
name: theory/g1_tower/L11702_bounded_binary_basis_phase
desc: |
  A bounded whole binary basis pays both planar directions; only their
  specified ternary phase or planar shape still needs an arithmetic bound.
tags: []
sources: []
id: L11702
statement: |
  Use the nonlinear grammar, coefficient lattice Lambda_0, weights w_j,
  R, ell, G and original precision E of L11700 and L11697, with m=3r,
  n=2r and alpha=log2 3. There is an integer basis v_1,...,v_n of
  Lambda_0 with W(v_i)<=(n+1)R/2, and some ell(v_i) is prime to three.
  The binary head-one coset has a representative a with W(a)<=1+nR/2.
  For distinct basis vectors v,w with ell(v) prime to three put
  U=W(v), V=W(w), M=3^G. Let lambda be the shortest Euclidean length
  of diag(U,V){(x,y) in Z^2: x ell(v)+y ell(w)=0 mod M}, and put
  eta=max(0,log2(sqrt(MUV)/lambda)). The specified guarded coset Xi_r
  contains b with W(b)<=(2n+3)R*3^(G/2)*2^eta. Its fully primitive
  original-source margin is at least T-log2 R-alpha G/2-eta-log2(2n+3),
  where T=E-alpha[n(m+17)+1]. Moreover
  T-log2 R-alpha G/2 >= (2-alpha)r^2/4+(37/2-9alpha)r
      +floor(sqrt(r+1))+18-9alpha.
  Thus choosing such pairs cofinally with eta=o(r^2) excludes one fixed
  ordinary positive integer source for this nonlinear grammar.
  The pair-selection hypothesis and arbitrary actual-H1 coverage are not proved.
status: proved
tier: 0
depends_on:
  - L11700
  - L11697
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11702_bounded_binary_basis_phase

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11702_bounded_binary_basis_phase/_proof|_proof]]: Integer size reduction and planar nearest-plane rounding give an explicit
source margin in terms of one remaining modular shape parameter.

[[theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/_index|evidence/]]: Exact finite planar phase certificates, deliberately skew short pairs,
whole primitive source identities and native controls.

***

The [proof](_proof.md) pays the directions by integer size reduction of
the full binary basis. A planar lattice estimate then isolates the
remaining arithmetic input. No short-vector selection theorem at the
homogeneous mean height is assumed.

The conditional gain has leading coefficient (2-log2 3)/4. It is weaker
than the requested sharp eventual price in
[[theory/g1_tower/L11699_eventual_coset_price/_index|L11699]], but would
still exclude the stated nonlinear grammar. Neither that selection
hypothesis nor the complete actual-H1 supplier has been established.

[[theory/g1_tower/L11703_short_pair_shape_obstruction/_index|Short pairs can have very poor planar shape]],
so the choice of pair is a substantive requirement. A bound only for the
specified affine phase could replace a whole-plane shape estimate.

The [evidence](evidence/_index.md) replays exact finite pairs, full
primitive contents and both original residuals on one fixed source.
The result is author-recorded, tier 0; no independent review is asserted.

## Roadmap

The stated bounded-basis planar reduction is closed at author standing (tier 0; no independent review or Lean formalization). Proving the required ternary-phase or planar-shape bound for selected pairs (and the separate transfer to arbitrary H1 sources) remains open.
