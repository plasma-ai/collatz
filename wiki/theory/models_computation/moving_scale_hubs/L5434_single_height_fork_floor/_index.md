---
name: theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor
title: "A single-height complete-mask fork lower bound"
desc: "Two fertile cones yield exponent 21/16 at every reached large height and remove the adjacent-height restriction."
id: "L5434"
statement: "Use W(A), omega and K(A)=32 log_2 A+7 from L5429. Put c=2^(-46), B0=18660, X=(A/2-1)/2^52. For fertile odd w let e0 in {1,...,6} satisfy 2^e0 w=7 mod9, r_i=(2^(e0+6i)w-1)/3 for i=0,1, and R0=max r_i<2^11 w. If w reaches 2A and X>=64R0, then W(A)>=2 omega(w)(c/B0)^2(X/R0)^(21/16). Thus liminf over dyadic A of W(A)/A^(21/16)=0 implies boundedness. An eventual W(A)=O(A^beta), 0<=beta<21/16, implies M(m)=O(m^((37/16)/(21/16-beta)))."
status: "proved"
tier: 0
depends_on: ["L5429", "L5433"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# A single-height complete-mask fork lower bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_proof|_proof]]: Two fertile cones yield exponent 21/16 at every reached large height and remove the adjacent-height restriction.

***

The [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm definition and local identity]]
remain unchanged. The [[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_index|single-height support floor]]
places both inverse cones at the same prescribed height, so the lower bound
holds at each sufficiently large scale reached by one fixed root.

For precision, \(W(A)=\sum_{v<2A,\ v\text{ odd}}\omega(v)f_{2A}(v)B_K(v)\),
where \(\omega(v)=2^{-\lfloor\log_2v\rfloor}\), \(f_H\) is complete
eventual exit above \(H\), and \(B_K\) counts ordered pairs of distinct
actual supported first-hit prefixes entering \(v\) through different odd
children. Both incoming arms have between 1 and \(K\) odd edges and stay
below \(H\). Cycle components are killed by \(f_H\). No time cap is
placed on the common future.

The [[theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound/_index|open exponent 163/128 upper premise]]
would, through this consumer, imply \(M(m)=O(m^{296/5})\).
Neither that premise nor the weaker cofinal premise is proved here.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.
