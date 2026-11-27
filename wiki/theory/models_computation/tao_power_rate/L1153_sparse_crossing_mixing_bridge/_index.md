---
name: theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge
title: "L1153: sparse crossing budgets imply twisted exponential mixing"
desc: "Conditional implication from the sparse-chain depth budget to uniform exponential Fourier decay of the joint Syracuse offset-size law."
tags: []
sources: []
id: "L1153"
statement: "The sparse-crossing statement L1152 implies the size-twisted exponential Fourier hypothesis (H) defined in the shared offset-size notation."
status: "proved"
tier: 0
depends_on: ["L1150", "L1151", "L1152"]
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T13:14:24Z
---

# L1153: sparse crossing budgets imply twisted exponential mixing

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof|_proof]]: Predictable drift bounds, uniform overshoot moments, and a many-triangle discount turn (SC) into joint exponential Fourier decay.

***

## Statement

If [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|the sparse-crossing statement L1152]] holds, then **(H)**
in [[theory/models_computation/tao_power_rate/notation|the joint offset-size notation]] holds. Consequently
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150]] gives a power bound for bad-start harmonic mass.

## Standing and dependency roles

**Proved, author-recorded (tier 0), as an implication.** L1152 is an explicit
unproved hypothesis; this card does not assert exponential mixing itself.
The [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof|proof]] uses predictable exponential supermartingales,
uniform renewal-overshoot bounds, and the separated-triangle white-exit
estimate. Its preliminary fixed-number corollary consumes
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151's fixed-crossing depth budget]]. The main sparse-chain
implication substitutes the hypothesis L1152 for that fixed-number input.

No independent review or Lean proof is retained. Verification is a reading of
the stopped-process argument, including the horizontal horizon, conditional
overshoot estimate, and the many-triangle discount. Finite Fourier experiments
are not premises and cannot establish its uniform hypothesis.

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154's height reduction]]
shows that this argument needs the deterministic budget only for actual
chains with absolute tops at most $4n$, outside an exponential probability
exception. Its conditional potential criterion is an alternative input,
not a proof of L1152. The
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|exact white-point kernel]]
provides a second sufficient route to (H) that retains all walk probabilities.

## Roadmap

- [x] Exclude every fixed bound on crossing count as a source of failure of exponential mixing.
- [x] Prove the conditional sparse-chain bridge using overshoot moments and predictable selection.
- [ ] Prove or replace [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|the open deterministic hypothesis]].
- [ ] Independently examine the probability argument before substantial downstream use.

The [[research/models_computation/tao_power_rate/_index|research sketch]] records both deterministic and
probability-weighted possibilities at the remaining link.
