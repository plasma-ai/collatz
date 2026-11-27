---
name: theory/models_computation/moving_scale_hubs/L5446_block_monotonicity
title: "Universal quarter-power block monotonicity"
desc: "The complete own-length process has an explicit increase even when its entire cohort eventually reaches the small cycle."
id: "L5446"
statement: "For every dyadic R>=2 and every stage j, the capped quarter-power own-length transport of L5442 at H=R^3 satisfies Q_(j+1)<=Q_j."
status: "refuted"
tier: 0
depends_on: ["L5442"]
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Universal quarter-power block monotonicity

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5446_block_monotonicity/_refutation|_refutation]]: The complete own-length process has an explicit increase even when its entire cohort eventually reaches the small cycle.

***

This universal statement is false in the exact [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|quarter-power construction]].
The finite increase does not refute a sufficiently large constant, a small
power budget, or a cofinal upper estimate for the complete positive variation.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5446_block_monotonicity/_refutation|the retained refutation]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.
