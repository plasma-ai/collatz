---
name: theory/models_computation/moving_scale_hubs/L5407_actual_odd_transport_bound
title: "Actual odd cohorts admit eventual weighted transport contraction"
desc: "Actual odd cohorts admit eventual weighted transport contraction."
id: L5407
statement: "For the shortcut 3x+1 map and the exact R_A, K_A and g_A defined below, there exists k_0 such that every dyadic A=2^k with k>=k_0 satisfies sum_a g_(2A)(a)(K_A R_A)(a)^2 <= (97/40) sum_b g_A(b)R_A(b)^2."
status: open
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Actual odd cohorts admit eventual weighted transport contraction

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

This is (P_o), an estimate only for the actual integer cohort. [[theory/models_computation/moving_scale_hubs/L5410_arbitrary_cohort_transport_bound/_index|The arbitrary-input replacement is false]]. Exact tests at dyadic heights from \(2^6\) through \(2^{17}\) pass; this finite range supplies no eventual threshold. [[theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_index|The conditional consumer]] explains why this coefficient would suffice together with the separate source estimate.

**Standing.** Open; neither an asymptotic proof nor a refutation is recorded. Finite tests do not establish this claim.

## How to verify

Read the definitions and exact open obligation above. The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated obligation remains open. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
