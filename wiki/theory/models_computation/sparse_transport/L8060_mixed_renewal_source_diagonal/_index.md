---
name: theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal
title: "L8060: Complete mixed returns preserve the original source diagonal"
desc: "Two-prime decoding covers every internal A/B state; exact word progressions give uniform nonleast moment bounds while retaining each least atom."
tags: []
sources: []
id: "L8060"
statement: "For the exact originals and deterministic partial A/B returns defined in Conventions and the proof, the complete stopped Q paths are disjoint at all unequal times, including between different originals. A finite word w=(r_0,...,r_k;b_0,...,b_(k-1)), r_i>=2 and b_i in {A,B}, has exactly n=n_w+Delta_w*l, l>=0, with 0<n_w<Delta_w and Delta_w=3*2^(89+3 sum r_i+3k+5 #B). For alpha_n=4/(n+1)^2, stopped energy equals sum_n alpha_n^2 min(N,tau_n). For p=1,2, S_k^(p)-H_k^(p) lies between zero and C_p s_p theta_p^k, with the constants and the finite phase-length-weighted bound given in the proof. The normalized energy limit equals lim_k H_k^(2); its vanishing is not asserted."
status: "proved"
tier: 0
depends_on: ["L5150", "L5198", "L5199"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8060: Complete mixed returns preserve the original source diagonal

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_proof|_proof]]: Two-prime decoding covers every internal A/B state; exact word progressions give uniform nonleast moment bounds while retaining each least atom.

***

For the exact originals and deterministic partial A/B returns defined in Conventions and the proof, the complete stopped Q paths are disjoint at all unequal times, including between different originals. A finite word w=(r_0,...,r_k;b_0,...,b_(k-1)), r_i>=2 and b_i in {A,B}, has exactly n=n_w+Delta_w*l, l>=0, with 0<n_w<Delta_w and Delta_w=3*2^(89+3 sum r_i+3k+5 #B). For alpha_n=4/(n+1)^2, stopped energy equals sum_n alpha_n^2 min(N,tau_n). For p=1,2, S_k^(p)-H_k^(p) lies between zero and C_p s_p theta_p^k, with the constants and the finite phase-length-weighted bound given in the proof. The normalized energy limit equals lim_k H_k^(2); its vanishing is not asserted.

## Conventions and scope

Let T be the shortcut map, Q its exact burst quotient killed at o, L positive pushforward, and w_N(f)=sum_(t<N)L^t f. For a canonical state x=(j,v), put rho(x)=2^j v. An odd representative h has rank h+1. The original family uses

    B0=11510083621168371418028231,
    V0=42675344813797108805051237,
    r0>=2, t0=7 mod8,
    t0=(9V0+1)2^(-(3r0+1)) mod3^56,
    v=(2^(3r0+1)t0-1)/9, u=(1+4v)/9,
    n=(2^78(32u-5)-B0)/3^51, R=n+1, m=(3n+11)/4.

Every source is a positive canonical j=2 integer and has mass alpha_n=4/R^2. Its literal clocks 81 and 86 give 16v-1 and 9*8^r0*t0-5; its companion reaches 24u+1 at clock 78. The second source state is Q^23(pi(n)). These are the complete original guards, not independent rational phase parameters.

Use A if its next section lies in D. Use B only on its literal guard and a next section in D; that guard excludes A. Otherwise retain the actual positive exit. S_k,H_k,C_p,s_p,theta_p and the exact stopping convention are defined in the proof.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the faithful quotient and source weight]]; [[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198 supplies the coupled originals and literal initial chain]]; [[theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_index|L5199 supplies the chain-state decoding and least-source diagonal mechanism]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
