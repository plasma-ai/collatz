---
name: theory/g0_cycles/L2718_monotone_carry_target_preservation
desc: "A terminating positive carry normalization can destroy every literal target in the lower box beneath its terminal vector."
tags: []
sources: []
id: L2718
statement: |
  Let alpha be a positive cyclic word, f positive odd, and H_i>=0.
  Suppose the positive integer periodic vector R is a literal target:
  q_i=v2(R_i)<=H_i and 2^alpha_i*R_(i+1)=3R_i+f*2^q_i at all
  phases. Let Rbar be its positive cyclic carry normalization from
  L2717. Then there is a positive integer periodic vector W with
  W_i<=Rbar_i, v2(W_i)<=H_i and
  2^alpha_i*W_(i+1)=3W_i+f*2^v2(W_i) at every phase.
status: refuted
tier: 0
depends_on: [L2717]
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T05:01:45Z
---

# theory/g0_cycles/L2718_monotone_carry_target_preservation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2718_monotone_carry_target_preservation/_refutation|_refutation]]: A terminating positive carry normalization can destroy every literal target in the lower box beneath its terminal vector.

***

[[theory/g0_cycles/L2717_positive_cyclic_carry_normalization/_index|L2717 supplies the terminating normalization used in the statement]].
The failure already occurs at forcing one and a genuine literal input.
The input represents a fixed cycle and has a=2t, so it is an operation
counterexample, not an admitted primitive nonfixed source for the
ordinary-unit half-target implication.

**Standing.** Author-recorded refuted, tier 0. No independent verification
or solution of the complete ordinary-unit half-target implication is asserted.

The [refutation](_refutation.md) establishes the stated result. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence/_index|shared executable evidence]] states the exact checks,
inputs, full command, and limits. Run its evidence/main.py from the repository
root to reproduce the finite calculations.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|cyclic selection argument]] retains the open ordinary-source
supplier; the result here does not discharge it.
