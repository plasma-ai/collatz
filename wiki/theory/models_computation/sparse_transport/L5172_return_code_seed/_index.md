---
name: theory/models_computation/sparse_transport/L5172_return_code_seed
title: "L5172: Exact seeds and valuations for closed return codes"
desc: "The complete 2-adic seed and both prime conditions for an infinite closed return code, with the exact valuation at a change of center."
tags: []
sources: []
id: L5172
statement: "Let C=16679 and let k_i>=7 be integers, with K_n=sum_(i=1)^n k_i and M_n=K_n+11n. The unique 2-adic seed of the L5169 code is Z_0=-(C/2048)sum_(n>=1)2^M_n/3^K_n, where Z=Y+8. Its shifted tails satisfy v2(Z_i)=k_(i+1) and Z_i=(3^K_i Z_0+C P_i)/2^M_i, with P_i=sum_(j=1)^i 3^(K_i-K_j)2^(M_j-11). The code is realized forever by positive ordinary integers exactly when this seed is a positive integer. For a single guarded step Z'=(3^k Z+C2^k)/2^(k+11), v3(2048Z'-C)=k+v3(Z). If y*_k=-(8*3^k+295*2^k)/(3^k-2^(k+11)), and l=v2(Z') differs from k, then v2(Y-y*_k)=k+11+min(k,l)."
status: proved
tier: 0
lean: Collatz.L5172.claim
depends_on: ["L5169"]
created: 2026-10-27T00:29:33Z
updated: 2026-11-24T18:27:42Z
---

# L5172: Exact seeds and valuations for closed return codes

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5172_return_code_seed/_proof|_proof]]: The complete 2-adic seed and both prime conditions for an infinite closed return code, with the exact valuation at a change of center.

***

Let C=16679 and let k_i>=7 be integers, with K_n=sum_(i=1)^n k_i and M_n=K_n+11n. The unique 2-adic seed of the L5169 code is Z_0=-(C/2048)sum_(n>=1)2^M_n/3^K_n, where Z=Y+8. Its shifted tails satisfy v2(Z_i)=k_(i+1) and Z_i=(3^K_i Z_0+C P_i)/2^M_i, with P_i=sum_(j=1)^i 3^(K_i-K_j)2^(M_j-11). The code is realized forever by positive ordinary integers exactly when this seed is a positive integer. For a single guarded step Z'=(3^k Z+C2^k)/2^(k+11), v3(2048Z'-C)=k+v3(Z). If y*_k=-(8*3^k+295*2^k)/(3^k-2^(k+11)), and l=v2(Z') differs from k, then v2(Y-y*_k)=k+11+min(k,l).

**Dependency roles.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the exact guarded affine return and its literal words]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5172.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proof of L5169 for the guard and the
word outputs. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded and no independent review is asserted. The mathematical argument
and its exact scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
