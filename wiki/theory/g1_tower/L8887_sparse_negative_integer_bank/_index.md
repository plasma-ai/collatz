---
name: theory/g1_tower/L8887_sparse_negative_integer_bank
title: "A sparse positive source with dyadic bank minus seven"
desc: "A nonnegative source with growing support gaps and subexponential coefficients preserves a negative integer bank despite a positive finite real value."
tags: []
sources: []
id: L8887
statement: |
  There is an integer power series f(x) with f_0=1, all f_n>=0,
  infinitely many nonzero coefficients, consecutive nonzero support gaps
  tending to infinity, and log2 max_(i<=n) max(1,f_i)=O(sqrt(n)),
  such that its real value at 2/3 is finite and positive but its dyadic
  value is -7. Thus positivity, growing gaps, subexponential coefficient
  height, and a finite real value do not imply the cofinal paid relation
  hypothesis of L8884. No complete run-gap or H1 structure is asserted.
status: proved
tier: 0
depends_on: [L8884]
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# A sparse positive source with dyadic bank minus seven

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8887_sparse_negative_integer_bank/_proof|_proof]]: A nonnegative source with growing support gaps and subexponential coefficients preserves a negative integer bank despite a positive finite real value.

***

The source is an exact control for a proposed generic specialization
estimate. It does not refute an estimate that additionally uses full word
coefficients or H1. The impossible generic implication is identified by
[[theory/g1_tower/L8884_paid_short_relation_consumer/_index|the paid relation consumer]].

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
