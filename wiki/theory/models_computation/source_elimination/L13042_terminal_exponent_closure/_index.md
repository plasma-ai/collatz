---
name: theory/models_computation/source_elimination/L13042_terminal_exponent_closure
title: "Finite exact closure for a fixed terminal inverse block"
desc: "Positive integer price forces 1<=s<v<N; monotone least ternary exponents can certify the exclusion of every remaining terminal inverse length."
tags: []
sources: []
id: "L13042"
statement: "Let N,n,y be positive ordinary integers with n+1<2^N and y>=n+1. A native inverse word E^s O^v, s>=1,v>=0, can end at q<n only if 1<=s<v<N. If 3 divides y, no such word exists. Otherwise let a_v in {1,...,2*3^(v-1)} be the least positive exponent with 2^a_v*y=-1 modulo 3^v. An affordable terminal word exists if and only if some 1<=v<N has a_v<v and 2^v*(2^a_v*y+1)/3^v<n+1. The a_v are nondecreasing; if a_V>=N at any 1<=V<N, no v>=V can supply an affordable word. Each smaller a_v is obtained by least-positive reduction of any known higher-precision a_P."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Finite exact closure for a fixed terminal inverse block

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13042_terminal_exponent_closure/_proof|_proof]]: Positive integer price forces 1<=s<v<N; monotone least ternary exponents can certify the exclusion of every remaining terminal inverse length.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

This is a decision and stopping criterion for one fixed ordinary intermediate. It does not assert a uniformly small closing precision or an affordable continuation.

**Dependency roles.** The proof uses only the positive integer quotient in the native inverse formula and the elementary order of 2 modulo powers of 3.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group terminal
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
