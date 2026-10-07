---
name: theory/g2_divergence/L417_carry_four_gap_reduction/_refutation
desc: |
  Refutation of L417 as written: the proposition's bookkeeping predicate
  (that its composed inputs are not filed as claims here) is false;
  its successor L566 was itself refuted as stated and re-scoped.
tags: []
sources: []
created: 2026-07-27T12:52:50Z
updated: 2026-10-07T22:11:43Z
---

# theory/g2_divergence/L417_carry_four_gap_reduction/_refutation

***

## False predicate

The proposition explicitly asserts, as a bookkeeping predicate, that its
composed inputs -- among them the CARRY window trilemma, the saturation
ledger and DFA, the bounded-depth occupancy split, the depth-mantissa
factorization, the deep-funnel single inequality and the kernel exact
aggregate and pricing law -- are not filed as claims in this corpus.

That is a predicate about this repository's claim ledger, so one live
counter-claim is enough to refute it. The current tree supplies:

- The CARRY window trilemma is filed as [[theory/g2_divergence/L540_carry_window_trilemma/_index|L540]], an open claim.
- The saturation ledger and DFA is filed as [[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]], proved at tier 0 for its asserted clauses, with the rest in its open part.
- The bounded-depth occupancy split is filed as [[theory/g2_divergence/L542_bounded_depth_occupancy_split/_index|L542]], proved at tier 0 for its asserted clauses, with the rest in its open part.
- The depth-mantissa factorization is filed as [[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543]], at tier 0.
- The deep-funnel single inequality is filed as [[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]], proved at tier 0 for its asserted clauses, with the rest in its open part.
- The kernel exact aggregate and pricing law is filed as [[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|L545]], an open claim.

Every listed claim has a live claim card: L541--L544 stand at tier 0 and
L540 and L545 are open. Therefore the predicate is false.

## Scope of the refutation

This refutes L417 **only as written**: the argument above rests on the
bookkeeping predicate alone, and it transfers no grade from the inputs'
recorded standing. The mathematical core was carried forward as
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]], whose batch
fresh-context verification refuted it as stated -- the four-gap
exhaustiveness, the branch theorems and both design laws -- and re-scoped L566
in place to a conditional branch template that relies on none of these
inputs' results. On 2026-10-07 this section and the desc were corrected: they
had called L566 the corrected proposition consuming every filed input at its
own tier, and the core unrefuted.
