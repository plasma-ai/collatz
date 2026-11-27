---
name: theory/models_computation/growing_burst_arithmetic/L8184_native_pointwise_volume_bound
title: "L8184: Native pointwise multiplication-volume lower bound"
desc: "Pointwise multiplication volume can fall below the leading coefficient."
tags: []
sources: []
id: "L8184"
statement: "Use q_j of L8176 and u_j=q_(2j+2)-q_(2j). For every finite native positive Collatz prefix with T=2m and nonsingular leading increment minor (u_(1+i+j))_(i,j<m), put P=243,Q=128,lambda=Q/P, n=2m-t-1 and K_(n-1,t+1)={r in Z[z], deg r<=n-1: sum_i r_i lambda^i u_(n-1+h-i)=0 for h=1,...,t+1}. For every 0<=t<m, with d=rank K_(n-1,t+1), the Euclidean covolume ratio gamma=covol((Pz-Q)K_(n-1,t+1))/covol(K_(n-1,t+1)) is at least P^d, with covol(0)=1."
status: "refuted"
tier: 0
depends_on: ["L8176"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# L8184: Native pointwise multiplication-volume lower bound

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8184_native_pointwise_volume_bound/_refutation|_refutation]]: Exact counterexample to the statement and its scope.

***

Use q_j of L8176 and u_j=q_(2j+2)-q_(2j). For every finite native positive Collatz prefix with T=2m and nonsingular leading increment minor (u_(1+i+j))_(i,j<m), put P=243,Q=128,lambda=Q/P, n=2m-t-1 and K_(n-1,t+1)={r in Z[z], deg r<=n-1: sum_i r_i lambda^i u_(n-1+h-i)=0 for h=1,...,t+1}. For every 0<=t<m, with d=rank K_(n-1,t+1), the Euclidean covolume ratio gamma=covol((Pz-Q)K_(n-1,t+1))/covol(K_(n-1,t+1)) is at least P^d, with covol(0)=1.

## Standing and scope

The [exact counterexample](_refutation.md) records the counterexample.
This claim is tier 0, with no independent review or formal verification.
Source-dependent relative-height repairs remain open. The separate native cumulative zero-loss assertion is refuted by [[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|L8186]]; neither result refutes L529.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|exact finite evidence]] retains the required
inputs and checks every stated computational witness. Its finite domains do
not establish an infinite-orbit conclusion. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed
descent sketch]] states the operation enabled and the remaining target gap.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

The stated proposition is refuted at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|research sketch]] retains the stronger native and source-conditioned questions that the counterexample does not decide.
