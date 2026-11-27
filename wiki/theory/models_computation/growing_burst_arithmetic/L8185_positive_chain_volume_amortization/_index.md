---
name: theory/models_computation/growing_burst_arithmetic/L8185_positive_chain_volume_amortization
title: "L8185: Cumulative multiplication-volume bound from positivity"
desc: "Positive data do not force cumulative multiplication volume."
tags: []
sources: []
id: "L8185"
statement: "For every m>=1 and positive rational sequence v_0,...,v_(2m-1) with det(v_(1+i+j))_(i,j<m) nonzero, put P=243,Q=128 and, for 0<=t<m, n=2m-t-1 and K_(t+1)={r in Z[z], deg r<=n-1: sum_i r_i v_(n-1+h-i)=0 for h=1,...,t+1}. If gamma_t=covol((Pz-Q)K_(t+1))/covol(K_(t+1)), with covol(0)=1, then product_(t=0)^(m-1) gamma_t >= P^(sum_(t=0)^(m-1) rank K_(t+1))."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# L8185: Cumulative multiplication-volume bound from positivity

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8185_positive_chain_volume_amortization/_refutation|_refutation]]: Exact counterexample to the statement and its scope.

***

For every m>=1 and positive rational sequence v_0,...,v_(2m-1) with det(v_(1+i+j))_(i,j<m) nonzero, put P=243,Q=128 and, for 0<=t<m, n=2m-t-1 and K_(t+1)={r in Z[z], deg r<=n-1: sum_i r_i v_(n-1+h-i)=0 for h=1,...,t+1}. If gamma_t=covol((Pz-Q)K_(t+1))/covol(K_(t+1)), with covol(0)=1, then product_(t=0)^(m-1) gamma_t >= P^(sum_(t=0)^(m-1) rank K_(t+1)).

## Standing and scope

The [exact counterexample](_refutation.md) records the counterexample.
This claim is tier 0, with no independent review or formal verification.
This positivity-only witness is not itself native. The separate [[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|L8186]] refutes the native zero-loss assertion; source-dependent relative-height repairs remain open and L529 is not refuted.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|exact finite evidence]] retains the required
inputs and checks every stated computational witness. Its finite domains do
not establish an infinite-orbit conclusion. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed
descent sketch]] states the operation enabled and the remaining target gap.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

The stated proposition is refuted at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|research sketch]] retains the source-conditioned height questions and distinguishes this witness from the native refutation L8186.
