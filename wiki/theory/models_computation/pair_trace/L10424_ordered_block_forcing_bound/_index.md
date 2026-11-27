---
name: theory/models_computation/pair_trace/L10424_ordered_block_forcing_bound
desc: "The complete two-step ordered forcing budget remains open."
tags: []
sources: []
id: L10424
statement: |
  With the actual positive shortcut root tree, s=1/4 and all measures,
  operators and constants of L10422, there is a finite C such that
  kappa^{n+2}N((J_p^2-J^2)sigma_n^p)<=C for every n>=0.
  Every actual prefix and suffix multiplicity and fine phase is
  combined before the positive primitive is taken.
status: open
depends_on: [L10422]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10424_ordered_block_forcing_bound

[[theory/models_computation/pair_trace/_index|..]]

***

This would bound the positive source sum and exclude divergence through [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|the elementary integer consumer]], without L6000. By [[theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_index|the block/source equivalence]], this estimate is equivalent to bounded S. Its converse from L529 and strict strength relative to that target remain unknown. [[theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions/_index|The atomic counterexamples]] do not refute this aggregate statement. [[theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds/_index|The exact finite tests]] measure genuine cancellation before the norm.

**Dependency roles.** [[theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_index|L10422 supplies the exact block current and sufficient recurrence]].

## Standing

Open. No verification tier is assigned. The finite tests do not imply an all-depth bound.

## Roadmap

Prove the complete weighted endpoint estimate or find an actual counterexample to it. Atomic counterexamples alone do not decide this statement.
