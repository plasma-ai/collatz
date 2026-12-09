---
name: theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction
desc: "Natural scalar rule removal cannot delete a carry, boundary or live dynamic rule of the guarded labelled system."
tags: []
sources: []
id: L1207
statement: |
  Let T7 be the 163-rule prefix-mod-16 system of L1200, with carry rules A,
  left-boundary rules B, and the 50 live and 14 forced-hit dynamic copies D
  of L1204. Consider a rule-removal stage retaining A, all B and all 50 live
  D copies. Suppose its scalar interpretation is nonnegative integer valued,
  restricts on canonical binary numerals to a finite nonnegative integer
  weighted automaton, is weak under every retained rewrite occurrence, and
  drops by at least one under every occurrence of each rule it deletes.
  Then the stage deletes no A rule, B rule or live D copy. Consequently a
  finite sequence of such stages beginning with T7 deletes only forced-hit
  D copies and cannot remove all B or all D. Dimensions and interpretations
  may change between stages. [map: shortcut T; labels: binary prefix mod 16;
  strictness: contextual scalar unit drop; arithmetic: ordinary sum-product]
status: proved
tier: 0
depends_on: ["L1200", "L1202", "L1204", "L1205"]
created: 2026-10-24T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_proof|_proof]]: Masking preserves the live-rule invariant; nine-bit patterns force every carry rule.

***

The [proof](_proof.md) uses the finite E4 mask and the natural
small-value construction. The contextual unit-drop hypothesis applies to
every occurrence used in the canonical derivations, including internal
carry rules. A left-boundary-only strictness condition does not grant
permission to remove an internal rule.

## Standing

Author-recorded, tier 0. The full argument and its consumed premises are
written in the proof; no whole-statement independent verification or
Lean verification is asserted.
The finite evidence checks the carry-forcing patterns and the diagnostic
path decompositions, not this quantified obstruction.

This excludes a specified scalar rule-removal mechanism. It does not prove
Conjecture 4.13, exclude all termination processors, or assert a bounded
SAT or DRAT result. The 3x-1 and 5x+1 cycles remain uncertified.

## Dependencies and use

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200]]
defines the guarded labelled rewriting system.
[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|L1204]]
gives the remaining-rule invariant and E4 mask.
[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202]]
applies to the masked canonical value.
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205]]
gives small values; its proof's constant-value configuration construction
also supplies the positive proportion of free words used for the carry case.
The exact constant is nonnegative and can be zero. The proof includes
the empty-automaton and no-survivable-component branches; the probability
constant stays positive. The consumed growth and canonical-simulation
interfaces remain substantive premises.
The [[research/models_computation/guarded_mod8_termination/_index|whole-target sketch]]
states what is still missing from a termination argument.

## Roadmap

The stated obstruction to natural scalar rule removal is closed at author standing (tier 0; no independent review or Lean formalization). Developing non-scalar termination processors or settling Conjecture 4.13 in [[research/models_computation/guarded_mod8_termination/_index|the guarded-mod8 termination sketch]] remains open.
