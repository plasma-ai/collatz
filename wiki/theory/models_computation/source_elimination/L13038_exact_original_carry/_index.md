---
name: theory/models_computation/source_elimination/L13038_exact_original_carry
title: "Exact original-bank carry membership"
desc: "An exact carry-language intersection retains the whole original price; varying the affordable coefficient cannot change the reverse ternary guards at fixed word parameters."
tags: []
sources: []
id: "L13038"
statement: "Let n,X be positive integers, b>=1 and s>=v>=0 integers. Let C_(s,v) be the affine carries of all length-s shortcut words with v odd letters, H=2^s*X+3^v, M=3^(b+v), and c_max the largest odd integer at most floor(n/2^b). A positive odd original q=2^b*c-1<n, c odd, has a native O^b prefix and a native length-s, v-odd tail ending at X if and only if c_max>=1 and some B in C_(s,v) lies in [H-c_max*M,H-M] with B=H-M modulo 2M. The corresponding c is (H-B)/M. Along any fixed reverse tail parse, every ternary divisibility guard is independent of c throughout this progression."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Exact original-bank carry membership

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13038_exact_original_carry/_proof|_proof]]: An exact carry-language intersection retains the whole original price; varying the affordable coefficient cannot change the reverse ternary guards at fixed word parameters.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

The equivalence decides a fixed source cut and fixed word parameters. It does not force a paid source visit or a choice of those parameters.

**Dependency roles.** The affine recurrence and native-integrality argument are proved directly here.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group bank
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
