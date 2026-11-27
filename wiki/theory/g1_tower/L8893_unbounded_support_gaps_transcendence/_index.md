---
name: theory/g1_tower/L8893_unbounded_support_gaps_transcendence
title: "Unbounded support gaps force formal transcendence"
desc: "A characteristic-zero algebraic series cannot have arbitrarily long zero blocks followed by further nonzero coefficients."
tags: []
sources: []
id: L8893
statement: |
  Let f be a formal power series over Q with infinite support and
  unbounded gaps between
  consecutive support exponents. Then f is transcendental over Q(X).
  In particular a complete source
  f=1+sum_(j>=1)2^G_(j-1)(2^g_(j-1)-1)X^S_j, where d_j,g_j>=1,
  S_j=sum_(i<j)d_i and G_j=sum_(i<j)g_i, is formally transcendental
  if the d_j are unbounded. This makes no algebraicity assertion
  about that complete source's dyadic value f(2/3).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# Unbounded support gaps force formal transcendence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8893_unbounded_support_gaps_transcendence/_proof|_proof]]: A characteristic-zero algebraic series cannot have arbitrarily long zero blocks followed by further nonzero coefficients.

***

This supplies formal transcendence, including for complete H1 words
with shallow letters. It also supplies the nonrationality hypothesis
needed by the contact-module argument. It does not provide any
arithmetic escape from the original specialized bank.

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
