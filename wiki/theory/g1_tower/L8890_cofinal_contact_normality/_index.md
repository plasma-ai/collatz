---
name: theory/g1_tower/L8890_cofinal_contact_normality
title: "Cofinal normality of a nonrational contact module"
desc: "A two-vector discrepancy construction gives cofinally full evaluation rank, without a height or waiting-time estimate."
tags: []
sources: []
id: L8890
statement: |
  Let K be a field and f a formal power series over K, nonrational
  over K(X). For each
  fixed real 1<rho<2 there are unbounded integers L such that, with
  N=floor(rho L), the module M_N={(A,B) in K[X]^2: Af-B is divisible
  by X^(N+1)} has a K[X]-basis of vector degrees at most L. Its
  determinant is a nonzero constant times X^(N+1). Consequently the
  degree-at-most-L contact space evaluates onto K^2 at every q in
  K with q nonzero. No coefficient-height bound is part of the claim.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# Cofinal normality of a nonrational contact module

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8890_cofinal_contact_normality/_proof|_proof]]: A two-vector discrepancy construction gives cofinally full evaluation rank, without a height or waiting-time estimate.

***

This supplies cofinal formal evaluation rank. It does not supply cheap
independent images or exclude any dyadic integer bank. Its proof works
over any field and uses no property of a positive integer orbit.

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
