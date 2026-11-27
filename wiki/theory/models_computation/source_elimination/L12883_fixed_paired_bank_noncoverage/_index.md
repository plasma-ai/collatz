---
name: theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage
title: "Every finite concrete paired bank misses ordinary sources"
desc: "A negative virtual guard and an exact binary isometry obstruct every finite concrete selected-head bank, without producing a bad infinite positive orbit."
tags: []
sources: []
id: L12883
statement: "Put Delta=243*2^3940*t, N=527+Delta, n=(512*2^N-1129)/729, p=2^(N-1)-1 and v=3^2479*(3^Delta-1)/2^3942 for positive odd t. Their specified native prefixes reach (1+v,1+6561v), with p<n. For every finite bank of concrete source/head E/O word pairs at this entrance, infinitely many such t admit none of the following bank outcomes: a native uniform affine centered relation about 1 with any constant positive rational output ratio and strict source decrease from 1+v; a native numerical merger; or a source endpoint below n. Word lengths are fixed within the bank, and the ordinary inputs that miss it may depend on the bank."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Every finite concrete paired bank misses ordinary sources

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_proof|_proof]]: A negative virtual guard and an exact binary isometry obstruct every finite concrete selected-head bank, without producing a bad infinite positive orbit.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

The theorem concerns uniform centered affine identities and a fixed distinguished head. It is not noncoverage of every smaller original, not a statement about all parameterized clauses, and not a divergent-orbit construction.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|The paired-carry sketch states the conditional consumer and the remaining original-price acquisition gap]].

## How to verify

Run the exact finite checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|The evidence owner specifies the checked domains and required retained input]].
The symbolic proof supplies the unbounded conclusions; finite fixtures do not.

## Roadmap

The stated result is complete at author standing. The linked sketch's
universal original-price constructor remains open.
