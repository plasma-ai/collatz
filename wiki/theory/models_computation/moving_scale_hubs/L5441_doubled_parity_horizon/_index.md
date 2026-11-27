---
name: theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon
title: "A subfloor count through twice the parity horizon"
desc: "An injection into all finite parity words bounds early polynomial climbers beyond the initial uniform horizon."
id: "L5441"
statement: "For the shortcut 3x+1 map, R=2^k with k>=1, t>=k an integer, and H>0, let N_t(R,H)=#{1<=n<R: max_(0<=j<=t) T^j(n)>=H}. Then N_t(R,H)<=(49/9)(7/2)^t((R+t/2)/H)^3. In particular N_(2k)(R,R^2)<=(49/9)(1+k/R)^3(49/32)^k=O(R^rho), where rho=log_2(49/32)<21/32. The same estimates hold for shortcut 3x-1 on positive integers."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# A subfloor count through twice the parity horizon

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_proof|_proof]]: An injection into all finite parity words bounds early polynomial climbers beyond the initial uniform horizon.

***

This controls a finite prefix, including a range beyond the first \(k\)
uniform parity bits. It does not bound the complete count \(N(R,H)\).
The [[research/models_computation/moving_scale_hubs/complete_climbers|complete-climber consumer]]
still needs a bound for sources whose first upper hit is later.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.
