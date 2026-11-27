---
name: theory/models_computation/moving_scale_hubs/L5410_arbitrary_cohort_transport_bound
title: "The residue-weight transport bound fails for arbitrary cohorts"
desc: "The residue-weight transport bound fails for arbitrary cohorts."
id: L5410
statement: "At every dyadic A>=4, using the actual shortcut 3x+1 first-exit graph and its fixed component weights g_A from L5406, every nonnegative vector f on old exit labels satisfies sum_a g_(2A)(a)(K_A f)(a)^2 <= (97/40) sum_b g_A(b)f(b)^2."
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# The residue-weight transport bound fails for arbitrary cohorts

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5410_arbitrary_cohort_transport_bound/_refutation|_refutation]]: Exact argument and scope for the claim.

***

The weights are fixed by the actual whole components, even when the input vector is varied. They are specified in [[theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_index|the conditional consumer's definitions]]. [[theory/models_computation/moving_scale_hubs/L5407_actual_odd_transport_bound/_index|The actual-cohort estimate]] does not assert this stronger operator inequality.

**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_refutation.md](_refutation.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
