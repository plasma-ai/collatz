---
name: theory/models_computation/growing_burst_arithmetic/L8195_finite_source_functional
title: "L8195: The finite source functional"
desc: "The finite source functional."
tags: []
sources: []
id: "L8195"
statement: "Let coprime positive integers P,Q, integers M>N>=0 with L=M-N-1>=1, positive integers y_0,...,y_M and integers d_0,...,d_(M-1) satisfy Q y_(j+1)=P y_j+d_j. Put b=N+1, e_k=(d_(k-i))_(i=0)^N for b<=k<M, E=span_Q{e_k}, K=E^perp intersect Z^(N+1), and s(a)=sum_(i=0)^N a_i y_(b-i). Then Q^L divides s(a) for every a in K, so s(a)!=0 implies sum_i |a_i|y_(b-i)>=Q^L. If s vanishes on all of K, there are rational coefficients c_b,...,c_M, not all zero, with sum_(k=b)^M c_k d_(k-i)=0 for every 1<=i<=N."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# L8195: The finite source functional

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8195_finite_source_functional/_proof|_proof]]: The finite source functional at its stated scope.

***

Let coprime positive integers P,Q, integers M>N>=0 with L=M-N-1>=1, positive integers y_0,...,y_M and integers d_0,...,d_(M-1) satisfy Q y_(j+1)=P y_j+d_j. Put b=N+1, e_k=(d_(k-i))_(i=0)^N for b<=k<M, E=span_Q{e_k}, K=E^perp intersect Z^(N+1), and s(a)=sum_(i=0)^N a_i y_(b-i). Then Q^L divides s(a) for every a in K, so s(a)!=0 implies sum_i |a_i|y_(b-i)>=Q^L. If s vanishes on all of K, there are rational coefficients c_b,...,c_M, not all zero, with sum_(k=b)^M c_k d_(k-i)=0 for every 1<=i<=N.

Negative digits are allowed in this finite statement. Positivity is used in the weighted bill, and coprimality is indispensable for the divisibility inference. The conclusion does not apply a fixed-dimensional theorem at growing dimension.

This is author-recorded, tier 0. The complete [argument](_proof.md) is elementary; no independent verification or Lean warrant is asserted.

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The finite claim has no remaining proof obligation at author standing. Its unbounded application retains the gap in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].
