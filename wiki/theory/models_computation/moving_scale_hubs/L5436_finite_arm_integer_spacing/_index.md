---
name: theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing
title: "Integer spacing for finite incoming arms"
desc: "The short prefixes staying above a lower cutoff have a deterministic pair bound, with no branch independence or full-group minimum premise."
id: "L5436"
statement: "Let A be dyadic, H=2A, K>=1, 4K<=R<=A/4, and N distinct ordinary sources in [A/4,A/2). For any of the shortcut maps 3x+1, 3x-1, 5x+1, ordered distinct source pairs admitting a common endpoint via prefixes with at most K odd inputs, each input at least R, number at most Q_R=3N(2K+1)(1+2AK/R). At a fixed endpoint their source count is at most 2(K+1)(1+2AK/R). For the W population of L5429, W_good(A,R)<=2Q_R/R, where both complete incoming arms including the meeting stay at least R. First ordinary dip packets p_u with pre-dip clock at most K satisfy sum p_u^2<=N+Q_R."
status: "proved"
tier: 0
depends_on: ["L5429"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Integer spacing for finite incoming arms

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_proof|_proof]]: The short prefixes staying above a lower cutoff have a deterministic pair bound, with no branch independence or full-group minimum premise.

***

The [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|actual finite-arm population]]
provides the application, but the spacing statement holds for each literal
comparison map. The bound counts pairs of initial ordinary integers, not
word pairs or meetings. Its finite odd clock is essential. It does not
bound the complete all-arm group by its minimum, a premise refuted by
[[theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_index|narrow inverse components]].

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.
