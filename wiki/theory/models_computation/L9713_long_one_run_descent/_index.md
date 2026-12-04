---
name: theory/models_computation/L9713_long_one_run_descent
title: "L9713: Ordinary descent for two longer one-run alphabets"
desc: "Every positive ordinary nonterminal cyclic source over A=112,B=1126 admits a positive ordinary nonterminal same-type target by B^q A^s -> 114 (1243)^(q-1) 1241 A^(s-1), q,s>=1, at H(x)=(409x-133)/486, with exact complete maximum (409M-532)/486<M."
tags: []
sources: []
id: "L9713"
statement: "Every positive ordinary nonterminal cyclic source over A=112,B=1126 admits a positive ordinary nonterminal same-type target by B^q A^s -> 114 (1243)^(q-1) 1241 A^(s-1), q,s>=1, at H(x)=(409x-133)/486, with exact complete maximum (409M-532)/486<M. The analogous construction for A=1112,B=11126 is B^q A^s -> 1113 (23213)^(q-1) 23212 A^(s-1), at H(x)=(113x-65)/162, with exact complete maximum (113M-260)/162<M. Neither construction requires a conductor coprimality gate."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# L9713: Ordinary descent for two longer one-run alphabets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9713_long_one_run_descent/_proof|_proof]]: Ordinary descent for two longer one-run alphabets.

***

The [[theory/models_computation/L9713_long_one_run_descent/_proof|proof supplies the construction and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Every positive ordinary nonterminal cyclic source over A=112,B=1126 admits a positive ordinary nonterminal same-type target by B^q A^s -> 114 (1243)^(q-1) 1241 A^(s-1), q,s>=1, at H(x)=(409x-133)/486, with exact complete maximum (409M-532)/486<M. The analogous construction for A=1112,B=11126 is B^q A^s -> 1113 (23213)^(q-1) 23212 A^(s-1), at H(x)=(113x-65)/162, with exact complete maximum (113M-260)/162<M. Neither construction requires a conductor coprimality gate.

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
