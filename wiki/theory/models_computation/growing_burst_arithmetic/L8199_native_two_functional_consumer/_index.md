---
name: theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer
title: "L8199: The native two-functional consumer"
desc: "The native two-functional consumer."
tags: []
sources: []
id: "L8199"
statement: "For a positive native Collatz prefix through M, let N>=2, L=M-N-1>=1, b=N+1, g_j,Y_j,d_j be the chart of L8197, and K the integer kernel of e_k=(d_(k-i))_(i=0)^N for b<=k<M. Define s(a)=sum a_iY_(b-i), Gamma(a)=sum a_i g_(b-i), B_Y(a)=sum |a_i|Y_(b-i), C_j=Y_j(2/3)^j, R_N=max_(1<=j<=b) C_(j+L)/C_j and mu_N=min_(L+1<=j<=M)n_j. Every a in K satisfies sum a_i g_(M-i)=3^L Gamma(a), and Gamma(a)!=0 implies B_Y(a)/(2^L|Gamma(a)|)>=mu_N/R_N. If (Gamma,s) on K has rational rank at most one, a nonzero polynomial Phi of degree at most L+1 annihilates d_j for 1<=j<=N-1. If the rank is two, there is an integer a in K with s(a)=0 and Gamma(a)!=0. For an infinite positive ordinary orbit, rank at most one on an unbounded increasing scale sequence with N_(t+1)<=5N_t/4 and L_t=floor(3N_t/4) implies eventual cyclicity. Conditional on the distinct-prefix bound of L6000, the bounded directional-price assertion L8200 would imply that every positive ordinary orbit is eventually cyclic."
status: "proved"
tier: 0
depends_on: ["L8196", "L8197", "L6000"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# L8199: The native two-functional consumer

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_proof|_proof]]: The native two-functional consumer at its stated scope.

***

For a positive native Collatz prefix through M, let N>=2, L=M-N-1>=1, b=N+1, g_j,Y_j,d_j be the chart of L8197, and K the integer kernel of e_k=(d_(k-i))_(i=0)^N for b<=k<M. Define s(a)=sum a_iY_(b-i), Gamma(a)=sum a_i g_(b-i), B_Y(a)=sum |a_i|Y_(b-i), C_j=Y_j(2/3)^j, R_N=max_(1<=j<=b) C_(j+L)/C_j and mu_N=min_(L+1<=j<=M)n_j. Every a in K satisfies sum a_i g_(M-i)=3^L Gamma(a), and Gamma(a)!=0 implies B_Y(a)/(2^L|Gamma(a)|)>=mu_N/R_N. If (Gamma,s) on K has rational rank at most one, a nonzero polynomial Phi of degree at most L+1 annihilates d_j for 1<=j<=N-1. If the rank is two, there is an integer a in K with s(a)=0 and Gamma(a)!=0. For an infinite positive ordinary orbit, rank at most one on an unbounded increasing scale sequence with N_(t+1)<=5N_t/4 and L_t=floor(3N_t/4) implies eventual cyclicity. Conditional on the distinct-prefix bound of L6000, the bounded directional-price assertion L8200 would imply that every positive ordinary orbit is eventually cyclic.

All finite assertions are unconditional at author standing. The whole-orbit implication is explicitly conditional on the open price assertion, and retains L6000 at author standing. No strictly weaker keystone classification or proof of L529 is claimed.

This is author-recorded, tier 0. The complete [argument](_proof.md) is elementary; no independent verification or Lean warrant is asserted.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8196_sharp_recurrence_gluing/_index|L8196 glues the local recurrence with its additive two-entry loss]]; [[theory/models_computation/growing_burst_arithmetic/L8197_native_parity_chart_rigidity/_index|L8197 supplies the native chart, full original lift and eventual-parity rigidity]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the distinct-prefix normalization bound only in the conditional infinite-orbit implication]].

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The finite claim has no remaining proof obligation at author standing. Its unbounded application retains the gap in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].
