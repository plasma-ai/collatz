---
name: theory/models_computation/source_elimination/L12882_one_sided_residual_plateau
title: "One-sided primitive residual descent fails"
desc: "An infinite ordinary family obstructs strict one-sided primitive-residual descent; coordinated cancellation can increase the source."
tags: []
sources: []
id: L12882
statement: "For shortcut 3x+1, let u be any positive integer congruent to 6 modulo 8. Start with source 1+u and smaller original 1+u/2, and advance the source once. With reciprocal-slope ratio U/V reduced and N_c=U(Y-1)-V(X-1), the state is (-1,3,1). No finite native block advancing only one side strictly decreases |N_c|. On the subguard u=6 modulo 64, the source prefix OO and head prefix EEOEO have a common affine preimage of 1 but give source displacement (9u+10)/4>u."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# One-sided primitive residual descent fails

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12882_one_sided_residual_plateau/_proof|_proof]]: An infinite ordinary family obstructs strict one-sided primitive-residual descent; coordinated cancellation can increase the source.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

This excludes the prescribed one-sided potential rule at every block length. It does not exclude coordinated blocks, noncentered integer decreases, or other originally smaller heads.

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
