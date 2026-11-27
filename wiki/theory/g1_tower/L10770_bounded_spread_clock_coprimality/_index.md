---
name: theory/g1_tower/L10770_bounded_spread_clock_coprimality
desc: |
  Integer spacing makes a bounded-spread primitive unit-toll cycle have coprime period and total clock.
tags: []
sources: []
id: L10770
statement: |
  Let Q>=3 be odd and let a primitive positive integer cycle with positive exponents have period t, total clock N, and bank ratio R. Put L=floor(log2(R)). For toll +1, if 2^L<=Q then gcd(N,t)=1. For toll -1 the sufficient hypothesis is 2^(L+1)<=Q. In particular a primitive toll +1 cycle with gcd(N,t)>1 has R>=2^ceil(log2(Q)).
status: proved
tier: 0
depends_on: [L10762]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10770_bounded_spread_clock_coprimality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10770_bounded_spread_clock_coprimality/_proof|_proof]]: Author proof of L10770, with integrality and control scope explicit.

***

## Statement

Let Q>=3 be odd and let a primitive positive integer cycle with positive exponents have period t, total clock N, and bank ratio R. Put L=floor(log2(R)). For toll +1, if 2^L<=Q then gcd(N,t)=1. For toll -1 the sufficient hypothesis is 2^(L+1)<=Q. In particular a primitive toll +1 cycle with gcd(N,t)>1 has R>=2^ceil(log2(Q)).

This repairs a clock-coprimality shortcut only under an explicit spread hypothesis. Unconditional coprimality for primitive integer cycles is neither proved nor refuted here.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies oddness and exact deterministic valuations of integral banks]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
