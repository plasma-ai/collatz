---
name: theory/models_computation/L5114_transient_burst_block_occupation
title: "L5114: finite sourced occupation within transient burst blocks"
desc: "Lowest-layer stays and repeated constant-layer expansions have a logarithmic residence bound and full-source square norm at most eight."
tags: []
sources: []
id: L5114
statement: >-
  Write pi(n)=(k+s,v) when n+1=2^k 3^s v and gcd(v,6)=1,
  Q(j,v)=pi(oddpart(3^j v-1)), and remove o=(1,1) from the
  positive state space to obtain X. Let K be incoming transport keeping
  exactly the Q edges within j=1 and the edges (j,v)->(j,u), j>=2,
  satisfying 2^(j+1)u=3^j v+1. All other edges are killed. Every K
  path is finite. Its number ell(j,v) of visited states is at most
  4+3 log_2 v. For a(j,v)=2^(-j)v^(-2) and G=sum_{t>=0}K^t,
  the nonnegative occupation Ga belongs to ell2(X) and has norm at
  most eight. If a is restricted to j<=J and v<2^k, J,k>=1,
  the omitted occupation has ell2 norm at most
  8*2^(-J)+2^(1-k)*(k+4).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T10:00:14Z
---

# L5114: finite sourced occupation within transient burst blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5114_transient_burst_block_occupation/_proof|_proof]]: Binary reserve consumption and a dyadic source sum bound all uninterrupted local occupation.

***

The [proof](_proof.md) counts actual positive integer paths. A lowest-layer
path strictly decreases its unit coordinate. A constant higher-layer
expansion consumes a fixed number of binary digits of a positive integer
residual. The source weights make the resulting logarithmic residence
cost summable, including every omitted source.

The result concerns uninterrupted blocks of the specified edges. It does
not bound repeated entrances after a different edge. The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|source-dependent reset sketch]]
states that remaining obligation and its failed valuation corrections.

This is an author-recorded result, tier 0. No independent acceptance,
Lean construction, or conclusion about general Collatz termination is
asserted. The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/_index|shared exact evidence]]
replays the residence identities, source panel with an infinite-tail
bound, reset witnesses, and native control cycles.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/main.py

The finite checks do not replace the proof of the infinite source bound.

## Roadmap

The specified local bound is proved. Its global consumer needs control
of the mass and joint incidence supplied by successive reset edges.
