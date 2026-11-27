---
name: theory/g1_tower/L8894_irreducible_contact_integer_bank_zero
title: "A formally irreducible quadratic can retain the integer bank"
desc: "An explicit degree-seven contact has positive fully paid budget and is irreducible over Q(X), yet vanishes at the original bank minus seven."
tags: []
sources: []
id: L8894
statement: |
  Let a_0=-7, e_n be the residue of a_n in {0,1} modulo 2, and
  a_(n+1)=3(a_n-e_n)/2. For f=sum e_n X^n one has f(2/3)=-7
  in Z_2. Let P=A_0+A_1 Z+A_2 Z^2 have ascending X-coefficient
  lists A_0=(0,1,0,2,1,-1,4,1), A_1=(1,-2,1,-3,-1,4,-5,-1),
  A_2=(-1,1,-1,2,0,-1,1,1). Then P is irreducible in Q(X)[Z]
  and P(X,f)=0 mod X^21. Its full norm
  W=sum_(j=0)^2 sum_(i=0)^7 |A_(j,i)|2^i3^(7-i)=21582
  satisfies 49W=1057518<2^21, but
  3^7 P(2/3,Z)=(Z+7)(542-373Z), so the original bank remains a root.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# A formally irreducible quadratic can retain the integer bank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8894_irreducible_contact_integer_bank_zero/_proof|_proof]]: An explicit degree-seven contact has positive fully paid budget and is irreducible over Q(X), yet vanishes at the original bank minus seven.

***

The conclusion is an exact counterexample to a specialization inference,
not a counterexample to L527. No original zero image may be discarded
when applying the quadratic construction.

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
