---
name: theory/g1_tower/L8896_adaptive_prime_quadratic_image
title: "A paid variable-prime quadratic image certificate"
desc: "Three independent quadratic images produce one image with no integer root using an explicitly bounded prime and paid integer coefficients."
tags: []
sources: []
id: L8896
statement: |
  Let L,N be nonnegative integers, f an integer formal power series,
  and let P_1,P_2,P_3
  in Z[X,Z] have X-degree at most L, Z-degree at most two, and
  P_i(X,f)=0 mod X^(N+1). Let v_i in Z^3 be the ascending coefficient
  vector, padded by zeros, of V_i(Z)=3^L P_i(2/3,Z)
  and suppose Delta=det(v_1,v_2,v_3) is nonzero. Write
  W_i=sum_(j=0)^2 sum_(k=0)^L |[X^k Z^j]P_i|2^k3^(L-k), and
  let B be the binary length of 2|Delta|. There is an odd prime
  p<=4(B+2)^2 not dividing Delta and integers |c_i|<p/2 such that
  V=sum c_i V_i is Z^2-a modulo p for a quadratic nonresidue a.
  Thus V has no integer root. The combination P=sum c_i P_i keeps
  the formal contact and has W(P)<=sum |c_i|W_i<(p/2)sum W_i.
  Moreover |Delta|<=6 W_1 W_2 W_3, so if W_i=2^O(L), this
  construction adds only O(log L) to their logarithmic cost.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# A paid variable-prime quadratic image certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8896_adaptive_prime_quadratic_image/_proof|_proof]]: Three independent quadratic images produce one image with no integer root using an explicitly bounded prime and paid integer coefficients.

***

This supplies a conditional arithmetic repair with all combination
costs paid. It is not a simultaneous-height theorem, and it is not
claimed to be a strictly weaker keystone than L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact|quadratic sketch]]
keeps the missing cofinal image and arbitrary-H1 estimates explicit.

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
