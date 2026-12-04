---
name: theory/models_computation/L9714_mixed_one_run_return
title: "L9714: A compatible mixed one-run return"
desc: "Set A=112,B=1126,U=1112,H(x)=(409x-133)/486 and T0=114123214131321116."
tags: []
sources: []
id: "L9714"
statement: "Set A=112,B=1126,U=1112,H(x)=(409x-133)/486 and T0=114123214131321116. Every positive ordinary nonterminal source admitting a cyclic parse by A, B^q A^s (q,s>=1), and B U B^q A^h (q>=2,h>=1) admits a positive ordinary nonterminal same-type target: use the 112/1126 rows of L9713 and replace each mixed module by T0 (3124)^(q-2) 1 A^(h-1). Its complete maximum is at most (409M-532)/486<M, with no conductor gate."
status: "proved"
tier: 0
depends_on: ["L9713"]
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# L9714: A compatible mixed one-run return

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9714_mixed_one_run_return/_proof|_proof]]: A compatible mixed one-run return.

***

The [[theory/models_computation/L9714_mixed_one_run_return/_proof|proof supplies the construction and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Set A=112,B=1126,U=1112,H(x)=(409x-133)/486 and T0=114123214131321116. Every positive ordinary nonterminal source admitting a cyclic parse by A, B^q A^s (q,s>=1), and B U B^q A^h (q>=2,h>=1) admits a positive ordinary nonterminal same-type target: use the 112/1126 rows of L9713 and replace each mixed module by T0 (3124)^(q-2) 1 A^(h-1). Its complete maximum is at most (409M-532)/486<M, with no conductor gate.

Digit strings are exponent words in application order, so $F_{uv}=F_v\circ F_u$.
The type is the odd-step count and exponent sum $(n,E)$, with conductor
$D=2^E-3^n$. Ordinary labels are positive odd integers with exact native
valuations. Complete height is $M=\max_j(3x_j+1)$, including every
unhalved production. Repetition of the terminal word has $E=2n$.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|The executable evidence]] reconstructs all
fixed word identities and production inequalities with exact arithmetic.
The prose proof supplies the unbounded quantifiers. Rational fixtures
are calibrations, not asserted ordinary cycles.

## Roadmap

The statement is complete at its stated hypotheses.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/_index|The source-coverage argument]] identifies the remaining
ordinary parsing and resonant quotient obligations. No general exclusion
of nonterminal ordinary cycles follows from this restricted statement.
