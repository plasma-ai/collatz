---
name: theory/g2_divergence/L9400_binary_macro_ordinary_exclusion
title: "GE_bin: exclude an ordinary infinite binary macro path"
desc: "Open exclusion of positive ordinary shortcut orbits whose parity tape is an infinite concatenation of 1101110 and 1110110."
tags: []
sources: []
id: L9400
statement: |
  No positive ordinary integer n has a shortcut Collatz parity word
  (one for odd) that is an infinite concatenation of
  M0=1101110 and M1=1110110. Equivalently there is no infinite
  positive integer path under the guarded maps
  G0(z)=(243z+287)/128, z=91 mod128, and
  G1(z)=(243z+251)/128, z=39 mod128.
status: open
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-12-04T02:20:16Z
---

# GE_bin: exclude an ordinary infinite binary macro path

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open, author-recorded. No proof or refutation is claimed.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|exact block calculation and supplier obligations]]
retain this target separately from conditional transport.

An ordinary infinite path here would diverge, have all depths at most
three and a pd clock in every block, and hence contradict
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
That is the relationship to the target, not a premise establishing
this exclusion. No strictly weaker-keystone status is asserted.

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) excludes one way to prove this: a termination certificate by affine maps over the naturals or the arctic semiring has no first stage for the two block rules]].
That leaves the exclusion open and removes only that route.

## Roadmap

Prove ordinary exclusion for all infinite block choices on one positive
integer, or supply a literal positive ordinary counterexample.
Finite changing-source lifts and formal 2-adic paths settle neither.
[[theory/g2_divergence/L9405_binary_macro_ceiling_dictionary/_index|The ceiling dictionary preserves ordinary integrality and rewrites existence as a restricted $243/128$ path]].
The least positive surviving original must tend to infinity with
survival length; the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_shadows|shadow and complexity tests]]
do not yet prove that stopping condition.
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence checks only the exact maps and finite block junctions]].
A published conjecture contains this exclusion:
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Conjecture 4.12 of Yolcu, Aaronson and Heule says that every nonconvergent Collatz trajectory contains a value 5 modulo 8]],
and it implies the claim, because an odd n is 5 modulo 8 exactly when
its next two shortcut steps are even, while a word in the blocks
`1101110` and `1110110` has no two even steps in a row and its orbit
diverges; the paper's Theorem 4.10, on the classes 2, 3, 4 and 6, does
not give it.
