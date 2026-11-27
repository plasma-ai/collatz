---
name: theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation
title: "L11932: Polynomial and numerical word cancellation"
desc: "Polynomial and numerical word cancellation."
tags: []
sources: []
id: "L11932"
statement: "For a binary word of length m and B count k put g=gcd(m,k), n=m/g, k0=k/g, U=422n+k0 and V=266n+k0. For prefix counts b_j define f_j=k j-m b_j and H_f(T)=sum over j with f_j=f of T^(floor(j/n) modulo g), 1<=j<=m. Put W=gcd(T^g-1, all H_f) and R=(T^g-1)/W. The Laurent polynomial gcd of X^(422m+k)-Y^(266m+k) and the full path sum is W_hom(X^U,Y^V), up to monomial units. Evaluation at X=2,Y=3 gives D=G_alg D_res, S=G_alg S_res and gcd(D,S)=G_alg gcd(D_res,S_res) for positive-closing words. Moreover W(1)!=0 and period(w)=n*lcm of the orders e for which Phi_e divides R. Primitivity alone need not protect the top cyclotomic factor, and absence of polynomial cancellation does not protect a factor from numerical cancellation."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11932: Polynomial and numerical word cancellation

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation/_proof|_proof]]: Exact argument and scope controls.

***

For a binary word of length m and B count k put g=gcd(m,k), n=m/g, k0=k/g, U=422n+k0 and V=266n+k0. For prefix counts b_j define f_j=k j-m b_j and H_f(T)=sum over j with f_j=f of T^(floor(j/n) modulo g), 1<=j<=m. Put W=gcd(T^g-1, all H_f) and R=(T^g-1)/W. The Laurent polynomial gcd of X^(422m+k)-Y^(266m+k) and the full path sum is W_hom(X^U,Y^V), up to monomial units. Evaluation at X=2,Y=3 gives D=G_alg D_res, S=G_alg S_res and gcd(D,S)=G_alg gcd(D_res,S_res) for positive-closing words. Moreover W(1)!=0 and period(w)=n*lcm of the orders e for which Phi_e divides R. Primitivity alone need not protect the top cyclotomic factor, and absence of polynomial cancellation does not protect a factor from numerical cancellation.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

The [[theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation/_proof|complete proof]] is
author-recorded, tier 0. No independent review or formal verification is claimed.

## Roadmap

This stated claim is closed at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/_index|source-payment argument]] states its restricted scope
and the remaining ordinary-cycle exclusion gap.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/_index|evidence page]] specifies the exact finite
checks and their limitations. From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/main.py
```
