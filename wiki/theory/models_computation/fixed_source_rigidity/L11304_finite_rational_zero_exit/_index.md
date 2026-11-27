---
name: theory/models_computation/fixed_source_rigidity/L11304_finite_rational_zero_exit
title: "L11304: a positive rational zero row with an exact binary exit"
desc: "A finite positive odd-denominator path has a short zero row and substantial binary contact, then exits at the forced digit three."
tags: []
sources: []
id: "L11304"
statement: "For(p,q,c)=(2187,2048,139), word000001010000111000111111001 and y0=141342017679791077014095527936/50429095204865091494101063253>1, all28 recursively defined states are positive with odd denominators. The coefficient row of f=X^9+X^6-X^4-X-1 has18 zero digit convolutions and19 zero state values. Its next forced recurrence digit is3, and the last state has residue2045 modulo2048, so neither binary next digit preserves an odd denominator. The physical chart N=(128y0-2363)/139 is negative; this is not a positive ordinary-original counterexample or an infinite path."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11304: a positive rational zero row with an exact binary exit

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11304_finite_rational_zero_exit/_proof|_proof]]: A finite positive odd-denominator path has a short zero row and substantial binary contact, then exits at the forced digit three.

***

**Standing.** Author-recorded proof, tier 0. The uniform fixed-source
rigidity theorem remains open; no independent examination is claimed.

[[theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_index|The infinite integral-mass theorem]]
requires an infinite binary path. This exact finite witness identifies
why positive finite contact, even with fixed odd denominators and y0>1,
cannot replace that hypothesis.

## Roadmap

The [_proof.md](_proof.md) gives the complete argument and exact scope.
The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/_index|useful-row sketch]] explains its role and the
remaining source-conditioned estimate.

## How to verify

Read the proof and, from the repository root, run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/_index|evidence page]] specifies the finite
input domains, exact witnesses, arithmetic and reduced-check option.
The computation does not establish an unbounded height estimate.
