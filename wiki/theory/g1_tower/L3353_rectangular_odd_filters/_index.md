---
name: theory/g1_tower/L3353_rectangular_odd_filters
desc: Rectangular source contact admits image-preserving scalar filters after complete odd division, with exact precision, fibre geometry and a one-deposit limitation.
tags: []
sources: []
id: L3353
statement: |
  For an odd prime a, put q0=2/a and let K_(n,N) consist of pairs
  (P,C) of degree at most n with Pf-C=O(q^N), n<N. Use the image
  w=a^n(P(q0),C(q0)) and weights omega_l=2^l a^(n-l).
  The zero-image fibre over Q or Z_(2) is exactly
  (2-aq)K_(n-1,N). For fixed N, degree enlargement preserves
  every old odd-saturated image and can only decrease its fibre norm.
  For every real b(t) of degree d with b(1)=1 and n+d<N, scalar
  convolution p(t)->p(t)b(t), p(t)=a^n P(q0 t), is a limit of
  image-preserving odd-normalized integer lifts. All precision of the
  old normalized image is preserved; its source price is charged at
  the enlarged degree. Nonnegative filters contract both coefficient
  norms; a uniform filter gives ||p b||_2<=||p||_1/sqrt(d+1).
  For the full orbit source f_m=eta 2^J_(m-1)(2^e_m-1), J_-1=0,
  every contact image at the actual bank has at least
  M=N+J_(N-n-1) bits of precision, including after odd division.
  For f=q^m modulo q^N, 1<=m<=n<N<=n+m, the complete odd image is
  (u,v)=(a^m V+2^(N-m)U,2^m V), U,V in Z, and its fibre norm squared
  is (a^m V)^2/(n-m+1)+(2^(N-m)U)^2/(n-N+m+1).
  The guarded Euclidean minimum is a^m/sqrt(n-m+1), whereas the
  guarded normalized coefficient one-norm infimum is exactly a^m.
  Thus extra fibre dimension alone does not force a strict one-norm
  saving. No cofinal arithmetic size supplier is asserted.
status: proved
tier: 0
depends_on: [L3348, L3350]
created: 2026-10-27T10:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3353_rectangular_odd_filters

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3353_rectangular_odd_filters/_proof|_proof]]: Complete odd division licenses real mass-one filters as infima, while exact rectangular fibres and a one-deposit source delimit the available norm saving.

[[theory/g1_tower/L3353_rectangular_odd_filters/evidence/_index|evidence/]]: Exact rectangular image lattices, scalar filters, complete-gcd integer lifts, affine jets and actual positive, negative-sign and multiplier-five controls.

***

Author-recorded, tier 0. The [proof](_proof.md) gives the complete
odd-content construction and its limitations. The [evidence](evidence/_index.md)
recomputes exact image lattices, filters and integer witnesses, with
multiplier-five and negative-sign controls.

[[theory/g1_tower/_index|The g1 frame separates formal words from one positive integer orbit]].
[[theory/g1_tower/L3348_primitive_character_quotient/_index|The primitive quotient theorem supplies the weighted fibre infimum and odd reconstruction]].
[[theory/g1_tower/L3350_root_pinned_quotient/_index|The original-bank source identity supplies the integer specialization and its source price]].
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|The rectangular sketch records the remaining joint arithmetic bound and the tested repairs]].

The source here is the full odd-index source. Its coefficients are
neither the nonlinear three-phase moments nor the normalized affine
tails. A scalar filter may preserve an already proved image precision
even when the elementary precision bound at its new degree is smaller.

## Roadmap

The stated rectangular odd-content filter properties and one-deposit limitation are closed at author standing (tier 0; no independent review or Lean formalization). Proving the joint arithmetic bound in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|the rectangular-contact sketch]] remains open.
