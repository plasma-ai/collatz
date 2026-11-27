---
name: theory/g1_tower/L8891_finite_contact_character
title: "A finite determinant precision for the residual character"
desc: "An evaluated rank-two integer family determines a nonzero dyadic residual character from an explicitly bounded finite prefix."
tags: []
sources: []
id: L8891
statement: |
  Let (a_i,b_i) be a finite family in Z^2 of rational rank two and let
  eta be in Z_2. Put alpha=min_i v_2(a_i), ignoring zero entries, and
  beta=min_(a_i b_j-a_j b_i nonzero) v_2(a_i b_j-a_j b_i).
  Then c=min_i v_2(a_i eta-b_i) is finite and c<=beta-alpha. The
  prefix eta mod 2^(beta-alpha+1) computes c and the nonzero character
  chi(a,b)=2^(-c)(a eta-b) mod 2 on the integer span of the pairs.
  No bound on the size of a pair with chi=1 follows from this statement.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# A finite determinant precision for the residual character

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8891_finite_contact_character/_proof|_proof]]: An evaluated rank-two integer family determines a nonzero dyadic residual character from an explicitly bounded finite prefix.

***

This turns residual detection into a finite arithmetic task. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_normality|bank-root consumer]]
still needs a sufficiently cheap vector in the odd character coset.
The bounded-digit bank $-7$ tests that missing height requirement.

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
