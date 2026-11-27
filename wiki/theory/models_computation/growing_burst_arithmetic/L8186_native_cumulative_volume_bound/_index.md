---
name: theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound
title: "L8186: Native cumulative multiplication-volume bound"
desc: "Native cumulative multiplication-volume bound."
tags: []
sources: []
id: "L8186"
statement: "For every positive odd Collatz source and every m>=1 with T=2m and det(u_(1+i+j))_(i,j<m) nonzero, use the full native kernels K_(n,t) of L8182 with P=243, Q=128 and n=2m-t-1. Put gamma_t=covol((Pz-Q)K_(n-1,t+1))/covol(K_(n-1,t+1)), with covol(0)=1. Then product_(t=0)^(m-1) gamma_t >= P^(m(m-1))."
status: "refuted"
tier: 0
depends_on: ["L8182"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# L8186: Native cumulative multiplication-volume bound

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_refutation|_refutation]]: Exact argument and limitations at author standing.

***

For every positive odd Collatz source and every m>=1 with T=2m and det(u_(1+i+j))_(i,j<m) nonzero, use the full native kernels K_(n,t) of L8182 with P=243, Q=128 and n=2m-t-1. Put gamma_t=covol((Pz-Q)K_(n-1,t+1))/covol(K_(n-1,t+1)), with covol(0)=1. Then product_(t=0)^(m-1) gamma_t >= P^(m(m-1)).

## Standing and dependencies

The increment is u_j=q_(2j+2)-q_(2j), using the normalized native offsets
of L8182. Every aspect uses the same original source. Covolume is Euclidean
volume in the polynomial coefficient coordinates, and the terminal zero
kernel has covolume one.

This refutation is author-recorded, tier 0. No independent review or formal verification is asserted. The [complete argument](_refutation.md) retains its scope. [[theory/models_computation/growing_burst_arithmetic/L8182_paid_native_integral_descent/_index|L8182]] supplies the native kernel, full denominator and integral image convention; its rank and volume identities are used only at their stated finite scope.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|shared evidence]] replays all required finite witnesses with exact arithmetic. From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

Native zero-loss cumulative volume is false. The loss identity and the remaining one-source relative-height estimate are stated in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/volume_scope|the volume analysis]]; L529 remains open.
