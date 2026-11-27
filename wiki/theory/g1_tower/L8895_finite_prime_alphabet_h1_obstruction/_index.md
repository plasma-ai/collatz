---
name: theory/g1_tower/L8895_finite_prime_alphabet_h1_obstruction
title: "A finite prime alphabet fails on complete formal H1 words"
desc: "Constant even-run lengths force a residual root modulo every prime in any prescribed finite alphabet, while the formal word has tending pd depths."
tags: []
sources: []
id: L8895
statement: |
  For every finite set S of odd primes there are g>=1 and a complete
  word with d_j=j+max(4,g), g_j=g, such that its present-dominated
  depths tend to infinity and its complete source f is congruent to
  1 coefficientwise modulo every p in S. Its coefficients through degree n have size
  2^O(sqrt(n)). For integers 0<=L<=N, if P in Z[X,Z] has X-degree
  at most L and P(X,f)=0 mod X^(N+1), then V(Z)=3^L P(2/3,Z)
  satisfies V(1)=0 mod p for every p in S. Hence no such V is an
  irreducible quadratic modulo any prime in S. The word is formal;
  no positive ordinary integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# A finite prime alphabet fails on complete formal H1 words

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8895_finite_prime_alphabet_h1_obstruction/_proof|_proof]]: Constant even-run lengths force a residual root modulo every prime in any prescribed finite alphabet, while the formal word has tending pd depths.

***

This defeats a fixed-prime version of the quadratic certificate even
on a complete formal H1 word with small coefficients. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact|variable-prime repair]]
escapes this arithmetic obstruction conditionally on independent
images; their simultaneous height remains open.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) gives the complete argument.
The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|complete-source specialization sketch]] states
which open supplier this result supports and why L527 remains open.

## How to verify

Read the proof and its scope. The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable contact evidence]]
replays the retained finite witnesses, their full costs, and original
integer roots; it does not verify an infinite quantifier by computation.

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining gap at its author-recorded
standing. The cofinal paid specialization estimate in the linked sketch
is a separate open problem.
