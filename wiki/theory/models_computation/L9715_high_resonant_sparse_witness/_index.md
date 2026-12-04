---
name: theory/models_computation/L9715_high_resonant_sparse_witness
title: "L9715: High positive rational cuts do not force the sparse quotient gate"
desc: "For P=(12)^7 123, Q=(12)^8 123, c=410819791/5077565 and J=2236003291, the retained 56-node concatenation program defines a positive native rational cycle with 12422240500 P blocks and 6047399502 Q blocks, type (326078679038,516822478560), P-run lengths four or five, and Q-run length two."
tags: []
sources: []
id: "L9715"
statement: "For P=(12)^7 123, Q=(12)^8 123, c=410819791/5077565 and J=2236003291, the retained 56-node concatenation program defines a positive native rational cycle with 12422240500 P blocks and 6047399502 Q blocks, type (326078679038,516822478560), P-run lengths four or five, and Q-run length two. Every macro cut exceeds 926004444331; the initial cut is strictly between 1192155932623 and 1192155932624. The source is J-integral, v_J(D)=1, and the h=2 cut map of L9711 has J-valuation -1 at every valid recurring cut. Thus local J-integrality and these high native floors do not imply ordinary target recovery."
status: "proved"
tier: 0
depends_on: ["L9711"]
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# L9715: High positive rational cuts do not force the sparse quotient gate

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9715_high_resonant_sparse_witness/_proof|_proof]]: High positive rational cuts do not force the sparse quotient gate.

***

The [[theory/models_computation/L9715_high_resonant_sparse_witness/_proof|proof supplies the construction and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

For P=(12)^7 123, Q=(12)^8 123, c=410819791/5077565 and J=2236003291, the retained 56-node concatenation program defines a positive native rational cycle with 12422240500 P blocks and 6047399502 Q blocks, type (326078679038,516822478560), P-run lengths four or five, and Q-run length two. Every macro cut exceeds 926004444331; the initial cut is strictly between 1192155932623 and 1192155932624. The source is J-integral, v_J(D)=1, and the h=2 cut map of L9711 has J-valuation -1 at every valid recurring cut. Thus local J-integrality and these high native floors do not imply ordinary target recovery.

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

The counterexample refutes the local-integrality and height shortcut; the actual ordinary quotient implication remains open.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/_index|The source-coverage argument]] identifies the remaining
ordinary parsing and resonant quotient obligations. No general exclusion
of nonterminal ordinary cycles follows from this restricted statement.
