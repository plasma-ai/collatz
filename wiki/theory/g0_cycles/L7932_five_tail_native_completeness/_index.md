---
name: theory/g0_cycles/L7932_five_tail_native_completeness
desc: "An inhabited native half cell can require more than five final exponent changes; a six-tail correction repairs the retained example."
tags: []
sources: []
id: L7932
statement: |
  Let a primitive positive ordinary 3x+d source have 2t odd steps
  and total 2a, where d is positive odd, t>5 is odd, 3^t<2^a and a<2t,
  and its absolute half-height is nonconstant. If a positive ordinary
  native t-word target of total a exists, then some source rotation and
  some such target word have their first t-5 exponents equal.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7932_five_tail_native_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7932_five_tail_native_completeness/_refutation|_refutation]]: An inhabited native half cell can require more than five final exponent changes; a six-tail correction repairs the retained example.

***

The [finite counterexample](_refutation.md) has d=4371895 and (t,a)=(9,17).
The native target cell is inhabited, but no target retains the first four
exponents of any source rotation. Retaining three exponents succeeds.

**Standing.** Author-recorded exact finite refutation, tier 0; no independent
review. It does not refute a unit-source specialization or all translations.

**How to verify.** Run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/_index|complete prefix-tail domains]]
and inspect the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs|repaired ordinary target with all carries and ranks]].

## Roadmap

The five-tail native completeness assertion is false. A six-tail repair
works on this witness. General unit source-conditioned numerator selection
remains open; bounded-tail failure is not a general method barrier.
