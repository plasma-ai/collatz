---
name: theory/models_computation/L8436_positive_phase_mean_saturation
desc: "Positive weights of power-of-three total represent every strict interior integer of an affine-primitive source; arbitrary merged returns still require a smaller same-ratio cycle."
tags: []
sources: []
id: L8436
statement: "Let x_0,...,x_(N-1) be ordinary integers with gcd_i(x_i-x_0)=1, minimum m and maximum M. Every integer m<y<M is a strictly positive integer weighted mean of these rows with total weight 3^h for some h>=0. For a positive ordinary T_q cycle with q positive odd, gcd_i(x_i-x_0)=gcd_i(x_i), which divides q. Consequently, for a primitive such cycle X of type (N,K), a strict whole-maximum descent by fixed positive weights of power-of-three total on actual source phases, synchronized traversals and equal-type merged blocks with arbitrary positive winding exists if and only if there is a positive native T_q cycle Y with odd-step ratio K/N and m<max(Y)<M. This equivalence supplies no Y and does not cover pointwise chart switches changing the total clock ratio."
status: proved
tier: 0
depends_on: [L8432]
created: 2026-10-28T10:35:19Z
updated: 2026-10-28T10:35:19Z
---

# theory/models_computation/L8436_positive_phase_mean_saturation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8436_positive_phase_mean_saturation/_proof|_proof]]: Bezout corrections preserve positive weights and a prescribed power-of-three total; cyclic fixed-point equations characterize unrestricted merged returns.

***

## Roadmap

The [proof](_proof.md) gives the positive weights constructively and proves
the exact restriction to fixed weights, synchronized source phases and
equal-type merged blocks. No obligation remains for this conditional
statement. It supplies no smaller cycle.

In the [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/_index|source selection sketch]],
this identifies the missing return condition: unrestricted multiplicities
do not restrict the possible interior seeds. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/_index|guarded coincidence construction]]
permits changes of clock ratio and lies outside the equivalence here.

## Evidence and standing

Author-recorded, tier 0. No independent review or solution of L526 is
claimed. The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact evidence]]
constructs 3983 retained interior means, checks a complete offset-295
return, and retains the native control maps. The general result follows
from the written proof.

**Dependency role.**
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|L8432 specifies the equal-type mean schedules and pays their closed denominators]].
