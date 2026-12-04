---
name: theory/models_computation/L9703_complete_ab_descent
title: "L9703: ordinary A/B cycles admit strict complete-height descent"
desc: "Separate A and B recurring states close every run and remove the resonant cut obstruction."
tags: []
sources: []
id: L9703
statement: "Let A=(1,2), B=(1,2,4). Every positive ordinary nonterminal cyclic word over A,B yields a positive ordinary nonterminal cycle of the same type by replacing each maximal B^q A^r, q,r>=1, by 22 (232)^(q-1) 222 (12)^(r-1). At the run cuts the affine map is H(x)=(71x-5)/72. If the source complete maximum is M, the target complete maximum is exactly (71M-200)/81, strictly smaller. No conductor coprimality condition is required."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:29:40Z
---

# L9703: ordinary A/B cycles admit strict complete-height descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9703_complete_ab_descent/_proof|_proof]]: Separate A and B recurring states close every run and remove the resonant cut obstruction.

***

The [[theory/models_computation/L9703_complete_ab_descent/_proof|proof gives the complete construction and all-production bound]].
This is author-recorded tier 0, without independent or formal verification.
The statement constructs a smaller cycle from a source in its specified
language. Consequently a globally least-height hypothetical nonterminal
ordinary cycle cannot belong to that language under the stated conditions.
It does not exclude arbitrary sources outside those conditions.

## Conventions

Digit strings denote positive exponents in application order, so
$F_{uv}=F_v\circ F_u$. The type of a word is its odd-step count
and exponent sum $(n,E)$. Ordinary means positive odd integer labels with
every exponent equal to the exact valuation of $3x+1$. Complete height
is $M=\max_j(3x_j+1)$, including every unhalved production.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/evidence/_index|The exact executable evidence]]
reconstructs the identities, coefficient inequalities, native residues and
specified rational controls. The prose proof supplies the unbounded
quantifiers and the conditional recovery of ordinary integrality.

## Roadmap

The stated entire-alphabet constructor is complete. General source alphabets remain outside its conclusion.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|The source-coverage sketch]] states the remaining
obligations toward a universal descent.
