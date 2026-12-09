---
name: theory/g1_tower/L11703_short_pair_shape_obstruction
desc: |
  The nonlinear binary lattice has short independent ternary-unit pairs
  whose planar correction lattice is severely skewed.
tags: []
sources: []
id: L11703
statement: |
  In the nonlinear grammar and notation of L11702, for every sufficiently
  large r there are independent v,w in the binary head-zero lattice with
  W(v),W(w)<=10(n+1)R and ell(v)=ell(w) modulo M=3^G, both units modulo 3.
  With U=W(v), V=W(w), the two norms have ratio between 1/7 and 7.
  If lambda is the shortest Euclidean length of
  diag(U,V){(x,y):x ell(v)+y ell(w)=0 mod M}, then
  log2(sqrt(MUV)/lambda)>=alpha G/2-2
      =alpha*r^2/4+O(r^(3/2)), where alpha=log2 3.
  Thus shortness and ternary-unit values alone do not give the small
  planar shape loss needed in L11702. This does not rule out selecting
  another pair, a canonical-basis pair, or a cheap specified affine phase.
status: proved
tier: 0
depends_on:
  - L11700
  - L11702
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11703_short_pair_shape_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11703_short_pair_shape_obstruction/_proof|_proof]]: A small vector in the ternary kernel makes two comparable short
directions have the same unit image and a large planar shape loss.

***

The [proof](_proof.md) constructs a short ternary-neutral direction and
combines it with a bounded unit direction. Their equal ternary images
give a short vector in the planar correction lattice and a large shape
loss. This is a limitation of a uniform claim about all short pairs.

The [shared exact evidence](../L11702_bounded_binary_basis_phase/evidence/_index.md)
includes complete finite examples. The author-recorded obstruction does
not settle the selection gap in
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling|the fixed-source argument]].

## Roadmap

The stated skewed short-pair obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the pair-selection gap in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling|the fixed-source binary-coupling argument]] remains open.
