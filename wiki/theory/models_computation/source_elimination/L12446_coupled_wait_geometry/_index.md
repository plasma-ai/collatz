---
name: theory/models_computation/source_elimination/L12446_coupled_wait_geometry
title: "Coupled waiting times at the original price"
desc: "Exact two-wait admission, valuation matching, safe clock bounds and a joint exponent graph preserve the ordinary selection gap."
tags: []
sources: []
id: L12446
statement: >-
  For shifted inverse letters E(H)=2H-1 and O(H)=2H/3, let H>=R>=3 be positive integers and use E^r O^u E^s O^v with r>=0 and s,u,v>=1. Put X=H-1, L=2^r X+1, q=u+v and F=2^(s+u)L-3^u(2^s-1). The word is native iff 3^q divides F, and its endpoint is 2^v F/3^q. If its middle state h2=2^u L/3^u is at least R and its endpoint is below R, then s<v and v3(L)=u+v3(2^s-1). For such a payer, if R<2^N, then v<N, u<2N and r+s<3N+2. For 3-free X, lambda>=1 and 0<=e<lambda, let r_lambda be the least solution of 3^lambda dividing 2^r X+1. Along r=r_lambda+2*3^(lambda-1)k and u=lambda-e, the middle value minus one has difference valuation e+v3(k-k'). At fixed total wait T=r+s, admission is one exponent lift 2^s=-(2^(T+u)X+3^u)/(2^u-3^u) modulo 3^q. For 3-free X, on each parity class of T its compatible 3-adic first-wait coordinate satisfies v3(r(T)-r(T'))=u+v3(T-T'). Ordinary least representatives need not be monotone: canonical R=7382 is paid by Q=512 at clocks 0 and 12, although the total-wait lift with threshold 5*2^(T+q)<3^q and u=1 fails at T=1 and succeeds at T=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Coupled waiting times at the original price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_proof|_proof]]: Exact two-wait admission, valuation matching, safe clock bounds and a joint exponent graph preserve the ordinary selection gap.

[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence/_index|evidence/]]: Replays 13824000 literal small words, quotient valuations and joint exponent roots; checks the ordinary stopping counterexample and complete controls.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** The admission theorem and counterexample are derived directly; no prior claim is consumed.

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence/main.py
```

Replays 13824000 literal small words, quotient valuations and joint exponent roots; checks the ordinary stopping counterexample and complete controls. Successful execution confers no independent verification tier.
