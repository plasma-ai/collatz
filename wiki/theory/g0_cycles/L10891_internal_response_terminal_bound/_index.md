---
name: theory/g0_cycles/L10891_internal_response_terminal_bound
desc: "The final cluster slope is locally bounded using internal quiet responses alone."
tags: []
sources: []
id: L10891
statement: "On a literal positive BOD source with x0>=1, take two nonzero actual canonical presentations or ordinary pairs and cluster their presentation labels before cancellation into C0,...,Cr, r>=1, in temporal and height order. Retain actual primitive divisors, two-active reductions, fallbacks and inactive labels. Put lambda_j=sum_(i in Cj) gamma_i mu_i, Lambda=sum_j lambda_j, and w_j=P Lambda+sum_(k>j)lambda_k/3. If |w_j|<=B mu_(b_j) on every internal gap, where b_j is the last label of Cj, t is the first label of Cr, and L0,Lr are the endpoint cluster height widths, then |lambda_r/mu_t|<=48B+780*2^(L0+Lr). No bound on the response after Cr is required."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:48:18Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10891_internal_response_terminal_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10891_internal_response_terminal_bound/_proof|_proof]]: Argument and exact qualifications for L10891.

***

On a literal positive BOD source with x0>=1, take two nonzero actual canonical presentations or ordinary pairs and cluster their presentation labels before cancellation into C0,...,Cr, r>=1, in temporal and height order. Retain actual primitive divisors, two-active reductions, fallbacks and inactive labels. Put lambda_j=sum_(i in Cj) gamma_i mu_i, Lambda=sum_j lambda_j, and w_j=P Lambda+sum_(k>j)lambda_k/3. If |w_j|<=B mu_(b_j) on every internal gap, where b_j is the last label of Cj, t is the first label of Cr, and L0,Lr are the endpoint cluster height widths, then |lambda_r/mu_t|<=48B+780*2^(L0+Lr). No bound on the response after Cr is required.

Standing: author-recorded, tier 0. No independent verification, formal proof, complete rational supplier or integer-cycle conclusion is asserted.

The identity 3w0=(3P+1)Lambda-lambda0 controls the full cyclic slope. The large bottom coefficients become locally bounded only after division by the top multiplier. This is not a bound on their unscaled height.

[[theory/g0_cycles/L10891_internal_response_terminal_bound/_proof|The argument]] gives the proof and exact qualifications. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|runnable evidence]] gives the command, fixed inputs and domains.

**Area and target.** [[theory/g0_cycles/_index|The cycle chapter]] frames this result; [[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the complete supplier sketch]] states its role and remaining gaps.

## Roadmap

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/remaining_patterns|The residual classification]] keeps quietness, closeness and actual units together. The integral full-return supplier remains open and equivalent to L526.
