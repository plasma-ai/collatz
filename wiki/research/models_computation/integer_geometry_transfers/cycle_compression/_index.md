---
name: research/models_computation/integer_geometry_transfers/cycle_compression
title: "Cycle-specific arithmetic compression"
desc: "A complete strict-period descent sketch, exact integer boundary equations, terminal decoders, and tested failures of general selection."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# Cycle-specific arithmetic compression

[[research/models_computation/integer_geometry_transfers/_index|..]]

[[research/models_computation/integer_geometry_transfers/cycle_compression/arithmetic|arithmetic]]: Full conductors, exact joint corrections, affine localization, excision congruences, and the positive integer product bound.

[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|evidence/]]: Reconstruct complete calibration cycles and the 1819-step witness; check decoder tables, full conductors, bounded deletion tests, and native controls.

[[research/models_computation/integer_geometry_transfers/cycle_compression/selection_failures|selection_failures]]: Exact first tests, successful finite gadgets and failed scalable extensions, native controls, and the remaining integer-only selection problem.

***

The target is exclusion of every nonterminal positive integer cycle of
the shortcut map \(T(x)=x/2\) on even integers and \((3x+1)/2\) on odd
integers. The proposed operation acts on one complete cyclic word,
may change block lengths, and may use its full conductor and source
values. It need not commute with a shortcut step.

The argument is conditional and has one unsupplied construction:

1. Assume a nonterminal positive integer cycle of least period \(n\).
2. Choose a cyclic partition and replacement word. Solve all affine
   boundary equations simultaneously; the solution is unique.
3. **[GAP 1]** Select the word so that its full conductor divides its
   affine numerator, its periodic point is positive, and its actual least
   period is smaller than \(n\).
4. **[GAP 2]** Prove the same selection cannot send a nonterminal source
   to the terminal orbit. Several restricted decoding classes are held.
5. A nonterminal shorter output contradicts minimality; a terminal output
   contradicts the decoder. This is the conditional whole-target consumer.

The universal selection-and-decoding package is equivalent to the target:
it proves exclusion by step 5, and exclusion makes its nonterminal domain
empty. No strictly weaker keystone is established. The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, whose no-cycle statement is the consumer]].
All new results here are author-recorded, tier 0.

The [[research/models_computation/integer_geometry_transfers/cycle_compression/arithmetic|arithmetic interface]]
records where the original positive integer lattice enters, including the
coupled correction equations. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/selection_failures|selection tests]]
give the counterexamples and the exact surviving gap.

Held restricted results are:

- [[theory/models_computation/L5870_negative_fixed_block_deletion/_index|L5870 supplies an exact deletion coset and a negative-block terminal decoder]].
- [[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_index|L5871 supplies the modulo-21 boundary decoder]].
- [[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_index|L5872 refutes two rational-domain extensions of a successful finite gadget]].
- [[theory/models_computation/L5873_integral_local_swap_rigidity/_index|L5873 blocks small integral swap preprocessing above conductor 171]].
- [[theory/models_computation/L5874_rotation_concatenation_compression/_index|L5874 proves compression on a unit-weight rotation language]].
- [[theory/models_computation/L5875_shared_cycle_conductor_bound/_index|L5875 bounds the common-conductor mechanism]].

The
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|finite Boolean rigidity theorem]]
and
[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_index|continuous commuting rigidity theorem]]
concern preservation on the entire positive basin. They do not prohibit
this cycle-dependent construction. No theorem here excludes every such
construction either.

The finite gadget was tested under two scalable extensions, then its
whole source language was excluded directly. The final proposed covering
repair fails at a count obstruction; its first-coefficient-dip refinement
requires an existing open first-passage estimate in another frame.
There is no retained same-frame selector with a credible untested extension.
The reusable decoders remain available if a genuinely new integer selector
is supplied.
