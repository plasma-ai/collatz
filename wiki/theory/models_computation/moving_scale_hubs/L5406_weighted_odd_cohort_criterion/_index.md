---
name: theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion
title: "Two odd-cohort estimates suffice for boundedness"
desc: "Two odd-cohort estimates suffice for boundedness."
id: L5406
statement: "With the shortcut-map quantities and fixed weights defined below, suppose that for every sufficiently large dyadic A, O(A)<=(97/40)F(A) and Q(A)<=C A^(5/4) for a fixed finite constant C. Then F(A)=O(A^gamma) on dyadic heights, gamma=log_2(243/100)<41/32, and every positive integer 3x+1 orbit is bounded."
status: proved
tier: 0
depends_on: ["L5400", "L5405"]
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Two odd-cohort estimates suffice for boundedness

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_proof|_proof]]: Exact argument and scope for the claim.

***

Use the exact odd cohorts, transport, source and selected leaves of
L5405. The least starting integer \(\mu_A(b)\) of an exiting component
is odd. For residues \(2,5,8,11,14,17,20,23,26\) modulo \(27\), fix
respectively

\[
v=(1,1,160,1,1,6,1,1,5),\qquad q=9/8.
\]

Set \(g_A(b)=v(b\bmod27)q^{\lfloor\log_2\mu_A(b)\rfloor}\), and

\[
F(A)=\sum_b g_A(b)R_A(b)^2,\qquad
O(A)=\sum_a g_{2A}(a)(K_AR_A)(a)^2,
\]
\[
J(A)=\sum_a g_{2A}(a)\xi_A(a)^2,\qquad
Q(A)=\sum_a g_{2A}(a)(K_A\eta_A)(a)^2.
\]

Every output weight uses the minimum of the **whole output component**,
including old and new starts, not the minimum of a source subcohort.
Empty components are omitted. All sums are finite and retain the exact
exit-or-cycle mask.

The unproved hypotheses are [[theory/models_computation/moving_scale_hubs/L5407_actual_odd_transport_bound/_index|the actual-cohort transport estimate]] and [[theory/models_computation/moving_scale_hubs/L5408_selected_leaf_energy_bound/_index|the selected-leaf pair estimate]].
The argument consumes [[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_index|the exact primitive source decomposition]] and [[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|the boxed floor at its retained source standing]].

**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
