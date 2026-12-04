---
name: theory/models_computation/L9908_periodic_prefix_valuation
title: "Periodic prefix valuations give a total bounded check"
desc: "Exact periodic defects measure the longest compatible prefix of bounded period in three native block maps."
tags: []
sources: []
id: "L9908"
statement: "For each partial map q u'=p u+c on integers u>=m with (p,q,c,m)=(243,128,{-8,-9},1), (9,8,{-1,1},8), or (2187,2048,{0,128},18), retain an edge exactly when its quotient is integral. For a word W of length ell write q^ell u'=p^ell u+C_W and E_W(u)=(p^ell-q^ell)u+C_W. For every integer K>=1, F_K(u)=max over 1<=ell<=K and words W of floor(v2(E_W(u))/log_2 q) is total and natural. It equals the longest actual future prefix having a period at most K. If a=log_2 q and b=ceil(log_2 p), then a F_K(u)<bK+bitlen(u+1), and on an edge F_K(u')>=F_K(u)-1. Following the actual word and stopping at block exit or the first prefix with least period greater than K computes F_K in O(bitlen(u)+K) block steps and prefix-function operations, without a future-termination premise."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Periodic prefix valuations give a total bounded check

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9908_periodic_prefix_valuation/_proof|_proof]]: Exact periodic defects measure the longest compatible prefix of bounded period in three native block maps.

***

**Statement.** For each partial map q u'=p u+c on integers u>=m with (p,q,c,m)=(243,128,{-8,-9},1), (9,8,{-1,1},8), or (2187,2048,{0,128},18), retain an edge exactly when its quotient is integral. For a word W of length ell write q^ell u'=p^ell u+C_W and E_W(u)=(p^ell-q^ell)u+C_W. For every integer K>=1, F_K(u)=max over 1<=ell<=K and words W of floor(v2(E_W(u))/log_2 q) is total and natural. It equals the longest actual future prefix having a period at most K. If a=log_2 q and b=ceil(log_2 p), then a F_K(u)<bK+bitlen(u+1), and on an edge F_K(u')>=F_K(u)-1. Following the actual word and stopping at block exit or the first prefix with least period greater than K computes F_K in O(bitlen(u)+K) block steps and prefix-function operations, without a future-termination premise.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent examination or Lean verification. The stated scope
does not establish a global Collatz rank.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|evidence contract specifies the finite coverage and exact retained inputs]].

## Roadmap

The stated result is closed at author standing. Its role and the remaining
payment obligations are in the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|inverse-history research sketch]].
