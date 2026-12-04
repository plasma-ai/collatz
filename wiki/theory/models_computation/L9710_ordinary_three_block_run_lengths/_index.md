---
name: theory/models_computation/L9710_ordinary_three_block_run_lengths
title: "L9710: ordinary 12/123 cycles require both long and short A-runs"
desc: "Actual native B-input congruences and a maximum bound force one A-run of length at least eight, while positive expansion forces one of length at most seven."
tags: []
sources: []
id: L9710
statement: "Every positive ordinary cycle over A=12 and B=123 has at least one B, and among the cyclic A-run lengths between successive B blocks at least one is >=8 and at least one is <=7, with a zero length permitted for consecutive B blocks."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:12:01Z
---

# L9710: ordinary 12/123 cycles require both long and short A-runs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9710_ordinary_three_block_run_lengths/_proof|_proof]]: Actual native B-input congruences and a maximum bound force one A-run of length at least eight, while positive expansion forces one of length at most seven.

***

The [[theory/models_computation/L9710_ordinary_three_block_run_lengths/_proof|proof gives the full argument with its hypotheses]].
This is author-recorded tier 0, without independent or formal verification.

Digit strings denote positive exponents in application order:
$F_{uv}=F_v\circ F_u$, where $F_a(x)=(3x+1)/2^a$.
The type of a word is its odd-step count and exponent sum $(n,E)$.
Ordinary labels are positive odd integers and every exponent is the exact
valuation of $3x+1$. Complete height is $M=\max_j(3x_j+1)$.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/evidence/_index|The shared executable evidence]] checks the
exact identities, production forms and finite certificates used by this
argument. Its rational and finite-path fixtures are not ordinary cycles.
The proof supplies every passage from a finite check to an unbounded claim.

## Roadmap

This claim is complete at its stated scope.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/_index|The ordinary-source coverage sketch]] separates its
consequence from the unresolved universal descent toward L526.
