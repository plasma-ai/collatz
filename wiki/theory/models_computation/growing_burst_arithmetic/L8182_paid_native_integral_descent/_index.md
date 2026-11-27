---
name: theory/models_computation/growing_burst_arithmetic/L8182_paid_native_integral_descent
title: "L8182: Paid integral descent for native affine kernels"
desc: "Paid integral descent for native affine kernels."
tags: []
sources: []
id: "L8182"
statement: "Use the native positive 3x+1 quantities a_j,K_j,q_j,V of L8176 for one finite source, put u_j=q_(2j+2)-q_(2j), P=243, Q=128 and lambda=Q/P. For n>=1,t>=0,T=n+t+1 define K_(n,t)={p in Z[z], deg p<=n: sum_i p_i lambda^i u_(n+h-i)=0 for h=1,...,t} and Phi(p)=(sum_i p_i lambda^i, sum_i p_i lambda^i q_(2(T-i))). Then ker(Phi restricted to K_(n,t))=(Pz-Q)K_(n-1,t+1) as integer lattices. For nonzero p define beta(p)=min_(p_i nonzero)(v2(p_i)+7i+a_(2(T-i))), d_n=max_(0<=i<=n)(5i+K_(2(n+1-i))), D_n=3^d_n, L_n=1+q_(2(n+1)), and C_(n,t)(p)=beta(p)-log2(D_n L_n ||p||_1). If Phi(p) is nonzero, its fully primitive affine row has certified gain at least C_(n,t)(p). If p=(Pz-Q)r belongs to ker Phi, then C_(n-1,t+1)(r)>=C_(n,t)(p)+log2(P(P-Q)/Q). This holds for arbitrary native conductors and does not assert a height bound for an initial row or a source-nonzero descendant."
status: "proved"
tier: 0
depends_on: ["L8176", "L8178"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# L8182: Paid integral descent for native affine kernels

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8182_paid_native_integral_descent/_proof|_proof]]: Complete author argument and exact scope.

***

Use the native positive 3x+1 quantities a_j,K_j,q_j,V of L8176 for one finite source, put u_j=q_(2j+2)-q_(2j), P=243, Q=128 and lambda=Q/P. For n>=1,t>=0,T=n+t+1 define K_(n,t)={p in Z[z], deg p<=n: sum_i p_i lambda^i u_(n+h-i)=0 for h=1,...,t} and Phi(p)=(sum_i p_i lambda^i, sum_i p_i lambda^i q_(2(T-i))). Then ker(Phi restricted to K_(n,t))=(Pz-Q)K_(n-1,t+1) as integer lattices. For nonzero p define beta(p)=min_(p_i nonzero)(v2(p_i)+7i+a_(2(T-i))), d_n=max_(0<=i<=n)(5i+K_(2(n+1-i))), D_n=3^d_n, L_n=1+q_(2(n+1)), and C_(n,t)(p)=beta(p)-log2(D_n L_n ||p||_1). If Phi(p) is nonzero, its fully primitive affine row has certified gain at least C_(n,t)(p). If p=(Pz-Q)r belongs to ker Phi, then C_(n-1,t+1)(r)>=C_(n,t)(p)+log2(P(P-Q)/Q). This holds for arbitrary native conductors and does not assert a height bound for an initial row or a source-nonzero descendant.

## Standing and scope

The [complete author argument](_proof.md) records the proof.
This claim is tier 0, with no independent review or formal verification.
Its application to an infinite positive Collatz source remains open.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|exact finite evidence]] retains the required
inputs and checks every stated computational witness. Its finite domains do
not establish an infinite-orbit conclusion. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed
descent sketch]] states the operation enabled and the remaining target gap.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

The stated finite proposition is proved at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|remaining research obligation]] is the joint input-height and source-nonzero escape estimate, not the local division.
