---
name: theory/models_computation/moving_scale_hubs/L5408_selected_leaf_energy_bound
title: "Selected return leaves have subcritical transported energy"
desc: "Selected return leaves have subcritical transported energy."
id: L5408
statement: "For the shortcut 3x+1 map and the exact eta_A, K_A and g_A defined below, there exist finite C and k_0 such that for every dyadic A=2^k with k>=k_0, sum_a g_(2A)(a)(K_A eta_A)(a)^2 <= C A^(5/4)."
status: open
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T18:10:28Z
---

# Selected return leaves have subcritical transported energy

[[theory/models_computation/moving_scale_hubs/_index|..]]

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

This is (L_o). The selected leaves are the literal progression \(Z_A=\{m:(3A+1)/4\le m<A,\ m\equiv1\pmod3\}\). [[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_index|The deterministic pairing]] bounds their number within an old component. What is missing is a bound on pairs after their actual common future under K_A. [[theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_index|The conditional consumer]] keeps this obligation separate from old-cohort transport.

**Standing.** Open; neither an asymptotic proof nor a refutation is recorded. Finite tests do not establish this claim.

[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|The selected-leaf floor]]
shows that this estimate alone implies boundedness and an eventual
peak bound M(m)<8m^42. Its unweighted weakening already suffices;
the actual-cohort transport hypothesis is unnecessary for that consumer.
Thus this open estimate is at least as strong as the boundedness target,
not a certified weaker keystone.

## How to verify

Read the definitions and exact open obligation above. The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated obligation remains open. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
