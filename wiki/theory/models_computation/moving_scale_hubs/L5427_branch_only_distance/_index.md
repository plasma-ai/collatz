---
name: theory/models_computation/moving_scale_hubs/L5427_branch_only_distance
title: "The all-arm branching distance retains the three-cone floor"
desc: "An exact ancestry decomposition leaves a separate branch-pair statistic, with all arm lengths and the same boundedness consumer."
id: "L5427"
statement: "In the complete exiting forest of L5418, define Z_br by restricting the ordered same-exit distance sum to pairs with two nonempty arms before their first meeting. Put s(v) equal to the source indicator, ell(v) equal to the sum of incoming source distances to v, C(v)=h(v)-s(v), and L_u=ell(u)+h(u)omega(u). Then Z=2 sum_v s(v)ell(v)+Z_br and Z_br=2 sum_v sum_{u->v}(C(v)-h(u))L_u. The lower bound and boundedness implication in L5419 hold with Z_br in place of Z."
status: "proved"
tier: 0
depends_on: ["L5418", "L5419"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# The all-arm branching distance retains the three-cone floor

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_proof|_proof]]: An exact ancestry decomposition leaves a separate branch-pair statistic, with all arm lengths and the same boundedness consumer.

***

The [[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|complete first-meeting identity]]
splits according to whether one arm is empty. The
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|three disjoint cones]]
use only pairs with two nonempty arms, so their lower consumer survives.

This defines a separate statistic. No ancestry term is deleted from an equality
for the original \(Z\). All finite incoming lengths remain in \(L_u\),
and both paths must share their exact complete upper-exit label.

The upper estimate \(Z_{\rm br}(A)=O(A^{163/128})\) remains open. The narrow
spine counterfamily has zero branching distance, but complete narrow components
with several occupied branches also exist. The retained finite evidence checks
the two formulas by independently enumerating unordered pairs and both orientations.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_proof|_proof.md]].

## Roadmap

The stated reduction is proved at author-recorded tier 0. No independent verification is claimed; the upper estimates identified as open remain obligations.
