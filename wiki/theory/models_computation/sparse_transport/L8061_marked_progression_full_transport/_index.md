---
name: theory/models_computation/sparse_transport/L8061_marked_progression_full_transport
title: "L8061: One marked progression carries the full positive transport"
desc: "A fixed reserve-nine source progression admits every global atom through bounded transport and eliminates the separate other-original remainder."
tags: []
sources: []
id: "L8061"
statement: "Let P*={101188011517965070184929521047699451+3*2^116*l:l>=0}, a_P*(pi(n))=4/(n+1)^2, b*=L^23 a_P*, and c(x)=rho(x)^(-2). There are finite M,B independent of N such that ||w_N(c)||_2<=M||w_N(b*)||_2+B. Every member of P* enters the initial reserve-nine phase at literal clock 86 and Q clock 23. For the stopped mixed occupation U_N and unchanged positive exit measure c_exit, ||w_N(c)||_2<=M(||U_N||_2+||w_N(c_exit)||_2)+B. Following an initial A return, its section coordinate satisfies z_0+2<n+8. No estimate for the full positive exit or least-source occupation is asserted."
status: "proved"
tier: 0
depends_on: ["L5193", "L8060"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8061: One marked progression carries the full positive transport

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_proof|_proof]]: A fixed reserve-nine source progression admits every global atom through bounded transport and eliminates the separate other-original remainder.

***

Let P*={101188011517965070184929521047699451+3*2^116*l:l>=0}, a_P*(pi(n))=4/(n+1)^2, b*=L^23 a_P*, and c(x)=rho(x)^(-2). There are finite M,B independent of N such that ||w_N(c)||_2<=M||w_N(b*)||_2+B. Every member of P* enters the initial reserve-nine phase at literal clock 86 and Q clock 23. For the stopped mixed occupation U_N and unchanged positive exit measure c_exit, ||w_N(c)||_2<=M(||U_N||_2+||w_N(c_exit)||_2)+B. Following an initial A return, its section coordinate satisfies z_0+2<n+8. No estimate for the full positive exit or least-source occupation is asserted.

## Conventions and scope

The definitions of T,Q,L,rho and the exact originals are those of L8060. Kill the absorbing state. Each source is canonical j=2. A positive exit keeps its original n,R,m and weight; all mergers in its subsequent occupation remain included.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_index|L5193 supplies bounded-clock linear-height ancestors for every fixed two-prime progression]]; [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies the complete P* originals, internal decoding and exact positive split]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
