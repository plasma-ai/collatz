---
name: theory/models_computation/L9704_mixed_large_exponent_descent
title: "L9704: mixed 125 and 126 runs admit ordinary descent"
desc: "A compatible previous-letter state gives exact closure and a uniform maximum for mixed large-exponent runs."
tags: []
sources: []
id: L9704
statement: "Let A=(1,2), B_5=(1,2,5), B_6=(1,2,6), C_5=161, C_6=351, D_5=142 and D_6=332, with digit strings denoting exponent words. Every positive ordinary nonterminal cyclic source over A,B_5,B_6 yields a positive ordinary nonterminal target of the same type by replacing each maximal B_(e_1)...B_(e_q) A^r by 31 C_(e_1)...C_(e_(q-1)) D_(e_q) (12)^(r-1). Here q,r>=1 and H(x)=(23x-5)/24 at the run cuts. Its complete maximum is exactly (23M-80)/27 if the source maximum is M. No conductor coprimality condition is required."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:29:40Z
---

# L9704: mixed 125 and 126 runs admit ordinary descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9704_mixed_large_exponent_descent/_proof|_proof]]: A compatible previous-letter state gives exact closure and a uniform maximum for mixed large-exponent runs.

***

The [[theory/models_computation/L9704_mixed_large_exponent_descent/_proof|proof gives the complete construction and all-production bound]].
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

The mixed-alphabet construction is complete. It supplies no selector for arbitrary positive exponent words.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|The source-coverage sketch]] states the remaining
obligations toward a universal descent.
