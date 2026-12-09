---
name: theory/models_computation/source_elimination/L12274_prescribed_depth_ternary_coverage_limit
title: "Prescribed-depth ternary coverage limit"
desc: "A fixed E allowance cannot cover every original at every sufficiently large prescribed odd depth; early stopping and source-dependent depth remain possible."
tags: []
sources: []
id: L12274
statement: >-
  Let N(j)=181549864782+2*3^23*j and H0(j)=4(2^N(j)-1),
  where j ranges over nonnegative integers. For every integer C>=0,
  for every sufficiently large p there is an ordinary j such that
  no native inverse word ending O, with exactly p O letters and
  at most floor(3p/5)+C E letters, is admitted from H0(j).
  This remains true when arbitrary whole-word rewrites are allowed.
  It does not exclude a word at a source-dependent depth for every j,
  or an algorithm that stops paid branches and continues only an
  unpaid subset. Canonical endpoint and price requirements are not
  needed for this noncoverage conclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-09T08:08:24Z
---

# Prescribed-depth ternary coverage limit

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12274_prescribed_depth_ternary_coverage_limit/_proof|_proof]]: A fixed E allowance cannot cover every original at every sufficiently large prescribed odd depth; early stopping and source-dependent depth remain possible.

***

## Conventions

E(H)=2H-1 and O(H)=2H/3 are the shifted inverse letters; O requires
the entire current integer H to be divisible by 3. At each depth p,
all words in the specified class may be chosen anew. No nested-prefix
condition is imposed. The constant C is fixed before p and j; a real
finite allowance is covered by replacing it by a nonnegative integer
upper bound. The quantifier order is part of the assertion.

## Statement and standing

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone grade or solution of Collatz is claimed. Only the full-family, every-prescribed-depth architecture is ruled out; no Collatz conclusion follows.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|The source-selection sketch explains the exact consumer and the remaining original-price gap]].

## How to verify

Read the proof for the quantified assertion. From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|The shared evidence describes its exact finite coverage and required inputs]].
The executable tests supplement the argument; they do not replace its
unbounded quantifiers.

## Roadmap

The stated prescribed-depth fixed-E coverage obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Developing early-stopping or source-dependent depth selectors in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|the carry-lifting sketch]] remains open.
