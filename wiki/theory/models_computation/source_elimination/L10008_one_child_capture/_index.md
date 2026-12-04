---
name: theory/models_computation/source_elimination/L10008_one_child_capture
desc: "Both children of an unmerged native positive-original prefix can merge; their union is a guarded affordable payment at clock 19."
tags: []
sources: []
id: "L10008"
statement: "For every length-t native parity cylinder containing an L5511 positive original, suppose its source affine pair has no formal equal-coefficient merger with any terminal 3^(A+d)-1 by clock t. Then at most one of its two length-(t+1) subcylinders contains an L5511 positive original having such a merger at clock t+1 with a donor satisfying 1<=A+d<N-1. Formal merger means equality of both affine coefficients and constants with respect to Y=3^A; A and N belong to that subcylinder's fixed original."
status: "refuted"
depends_on: ["L5511", "L10001"]
tier: 0
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10008_one_child_capture

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10008_one_child_capture/_refutation|_refutation]]: Both children of an unmerged native positive-original prefix can merge; their union is a guarded affordable payment at clock 19.

***

For every length-t native parity cylinder containing an L5511 positive original, suppose its source affine pair has no formal equal-coefficient merger with any terminal 3^(A+d)-1 by clock t. Then at most one of its two length-(t+1) subcylinders contains an L5511 positive original having such a merger at clock t+1 with a donor satisfying 1<=A+d<N-1. Formal merger means equality of both affine coefficients and constants with respect to Y=3^A; A and N belong to that subcylinder's fixed original.

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive originals and rank]]. [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 supplies the formal grammar criterion]].

The [refutation](_refutation.md) is author-recorded, tier 0; it has not received independent adversarial verification.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [x] Retain the exact scoped argument and its required witnesses.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
