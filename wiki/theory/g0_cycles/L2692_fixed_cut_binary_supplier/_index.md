---
name: theory/g0_cycles/L2692_fixed_cut_binary_supplier
desc: "A full-U occupied strip with normalized minimum above one has a crossing cut whose entire signed binary orbit misses every target."
tags: []
sources: []
id: L2692
statement: |
  For every primitive positive rational unit source of totals (2t,2a),
  with 3^t<2^a<4^t, nonconstant absolute half-height, entire integer
  unoriented U and normalized physical minimum above one, suppose its
  actual forcing-f half cell is nonempty, where f is its reduced denominator.
  At every cut i with H_i=3, abs(U_i)=1 and U_i*U_(i+1)<0,
  let S_i^f=f*(P_i+Q_i) and B_i^f=f*min(P_i,Q_i).
  Then some residue +-2^n*B_i^f mod S_i^f, n>=0, is the cut-i
  value of a legal positive ordinary periodic half target at forcing f.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2692_fixed_cut_binary_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2692_fixed_cut_binary_supplier/_refutation|_refutation]]: Complete orbit exclusion at a height-three crossing, and transport to a target outside that orbit.

***

The [refutation](_refutation.md) gives a complete finite orbit and target
comparison at forcing 2617. **Standing:** author-recorded, tier 0.

**Conventions.** The paired coordinates, half-height, normalization and
legal target have the definitions in
[[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691's coordinate conventions]].
A cut is zero-based modulo t. Both signs and all nonnegative binary
exponents are allowed in the proposed supplier; zero is not a target.

This tests a fixed-cut supplier on full-U controls. Its counterexample has
nonordinary unit S and is not globally least at its actual forcing. It
does not refute the ordinary-unit implication, selection over all cuts,
or interleaved literal transport.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/modular_transport|Interleaving literal transport with binary edits]] supplies a checked
repair on this exact source. Proving its acceptance for an admitted
ordinary unit source remains open.
