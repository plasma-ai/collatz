---
name: theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion
title: "A finite-arm fork criterion for boundedness"
desc: "Three short fertile cones force a log-free fork lower bound while the exact upper-exit mask remains indispensable."
id: "L5429"
statement: "For dyadic A>=4, let S_A^- be the actual lower support of L5416, H=2A, omega(v)=2^(-floor(log_2 v)) and K(A)=32 log_2 A+7. Sum omega(v) over ordered distinct supported endpoint pairs with one complete upper-exit label, whose first common odd vertex v has two nonempty arms of at most K(A) odd edges; call the sum W(A). Then W has the finite-depth local recurrence in the proof. With theta,c,C0,B0 as in L5428 and r_i,R0 as in L5419, if w reaches 4A and X=(A/2-1)/C0>=64R0, then W(A)+W(2A)>=(omega(w)/2)(c/B0)^2(X/R0)^(41/32). Any eventual W(A)=O(A^beta), beta<41/32, or a cofinal adjacent-pair little-o bound at A^(41/32), implies boundedness. If W(A)<=D A^(p-delta) eventually with p=41/32 and 0<delta<p, then M(m)=O(m^((p+1)/delta))."
status: "proved"
tier: 0
depends_on: ["L5416", "L5419", "L5428"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# A finite-arm fork criterion for boundedness

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_proof|_proof]]: Three short fertile cones force a log-free fork lower bound while the exact upper-exit mask remains indispensable.

***

The [[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|actual supported endpoints]]
have distinct odd parts. The
[[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_index|constructive short floor]]
and the [[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|three-cone separation]]
give the lower bound using only the arms in this new definition.

This statistic is separate from the
[[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_index|all-arm branching distance]].
It does not upper-bound that distance or the whole hitting count. The new lower
consumer is what justifies using it as a sufficient criterion.

At the proposed upper exponent \(163/128\), the conditional record exponent
is exactly 292, with an unspecified multiplicative constant and no logarithmic
slack. The [[theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound/_index|required upper estimate]]
is open. Removing its future mask admits a lower bound of order \(A^{41/32}\)
from the known basin of 1, so finite word counting without that mask cannot
supply a subcritical bound.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_proof|_proof.md]].

## Roadmap

The stated reduction is proved at author-recorded tier 0. No independent verification is claimed; the upper estimates identified as open remain obligations.
