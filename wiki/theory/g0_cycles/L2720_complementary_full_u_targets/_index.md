---
name: theory/g0_cycles/L2720_complementary_full_u_targets
desc: "An occupied size-qualified full-U strip need not contain two complementary legal targets, even with every interior height allowed."
tags: []
sources: []
id: L2720
statement: |
  Let w be a primitive positive rational unit cycle word with totals
  (2t,2a), 3^t<2^a<4^t, nonconstant absolute half-height H, all
  unoriented U_i integral, and every physical value greater than one.
  Let f be its reduced denominator, and use its normalized alpha and
  numerator N(q), with D=2^a-3^t. If some legal periodic height word
  q in 0<=q<=H satisfies D|f*N(q), then some such q has both q
  and H-q legal and satisfies D|f*N(q) and D|f*N(H-q).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T06:56:07Z
updated: 2026-10-28T07:03:39Z
---

# theory/g0_cycles/L2720_complementary_full_u_targets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2720_complementary_full_u_targets/_refutation|_refutation]]: An occupied size-qualified full-U strip need not contain two complementary legal targets, even with every interior height allowed.

***

The [refutation](_refutation.md) gives the exact counterexample and its
scope. This does not refute the complete ordinary-unit half-target implication.

**Standing.** Author-recorded refuted, tier 0; no independent verification.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection/evidence/_index|shared executable evidence]]
reconstructs the input and checks the stated finite obligations. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection/_index|paired selection argument]] explains
which proposed step fails and which source-conditioned selection remains open.

## Roadmap

The stated claim has no remaining obligation at author standing. The
ordinary-source legal selection problem remains open at its exact scope.
