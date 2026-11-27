---
name: theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance
title: "Largest exit groups control the complete distance"
desc: "A dyadic band bound retains every incoming arm and the logarithmic factor in the largest-group reduction."
id: "L5423"
statement: "Let H=2A=2^K and use the exiting unit-source forest and Z(A) of L5418. Let G be the largest complete upper-exit group size. If the support is nonempty, put r0=floor(log_2 mu), where mu is its least occupied odd vertex. Then Z(A)<=(K-r0+1_{r0=0})G^2/4<=(K+1)G^2/4. For empty support G=Z=0. Consequently G(A)=O(A^(163/256)/sqrt(log A)) implies L5420; any eventual G(A)=O(A^rho) with rho<41/64 implies boundedness."
status: "proved"
tier: 0
depends_on: ["L5416", "L5418"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Largest exit groups control the complete distance

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance/_proof|_proof]]: A dyadic band bound retains every incoming arm and the logarithmic factor in the largest-group reduction.

***

The [[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|complete cut identity]]
and the [[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|unit-entrance floor]]
supply the two implications. This estimate includes ancestry pairs and all finite
incoming arm lengths.

A pure bound \(G=O(A^{163/256})\) gives
\(Z=O(A^{163/128}\log A)\) by this inequality. It still suffices for boundedness,
but the inequality alone does not give the exact upper exponent in
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|L5420]].
The complete group's least vertex cannot be replaced by the least escaping
integer of the whole graph: those belong to different populations.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance/_proof|_proof.md]].

## Roadmap

The stated reduction is proved at author-recorded tier 0. No independent verification is claimed; the upper estimates identified as open remain obligations.
