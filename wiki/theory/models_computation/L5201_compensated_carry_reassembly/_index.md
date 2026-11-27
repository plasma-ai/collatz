---
name: theory/models_computation/L5201_compensated_carry_reassembly
title: "L5201: compensated reassembly of complete carry chains"
desc: "An exact selector criterion preserves the original finite diagram; valid carry-chain reuse cannot send a nonterminal 3x+1 cycle to the terminal cycle."
tags: []
sources: []
id: L5201
statement: "For a nonnegative integer T_(m,s) cycle with odd m>=3 and odd s, use L5200's antidiagonal chains D_u and A_u. For any P>=1 and selector phi:Z/P->Z/p set new_b_(t,j)=A_(phi(t+j))(j), new_c_(t,j)=D_(phi(t+j))(j) for j>=1, and new_c_(t,0)=s e_(phi(t)). This field is a literal nonnegative integer cycle if and only if 2D_(phi(u+1))(1)=(m+s)e_(phi(u)) and, for every j>=1, (m-1)(e_(phi(u-j))-e_(phi(u)-j))A_(phi(u))(j)=2(D_(phi(u+1))(j+1)-D_(phi(u)+1)(j+1)). If (m,s)=(3,1) and the source is positive and nonterminal, every valid such reassembly is positive and nonterminal."
status: proved
tier: 0
depends_on: [L5200]
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# L5201: compensated reassembly of complete carry chains

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5201_compensated_carry_reassembly/_proof|_proof]]: Subtracting the old and new tile equations gives the exact compensation rule; terminal carry signatures recover original labels.

***

The source period p and selected period P need not be least periods.
Every argument of phi is reduced modulo P; all old phase indices are
reduced modulo p. New parities are e_(phi(t)) because A_u(0)=e_u.
The copied carries are part of the constructed field: validity requires
that these be its actual carries, not merely that recomputing carries
from the copied digits gives a cycle.

**Dependency role.**
[[theory/models_computation/L5200_finite_carry_cylinder/_index|L5200 supplies the finite-diagram equivalence and the reconstruction identities]].
The [proof](_proof.md) derives the two exact constraints and shows that
the literal terminal signatures would force a source label 1 or 2.

**Standing.** Proved at author-recorded tier 0, with no independent
verification. This is a conditional validity theorem; it asserts neither
the existence of a new selector nor a decrease of the maximum.

## Verification

Read the proof. The shared exact checker tests the constraints, terminal
signatures, a failed parity-history match, and complete bounded output
classifications:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

The validity criterion and automatic nonterminality are closed at author
standing. The [[research/models_computation/finite_binary_carry_surgery/_index|whole-target argument]]
still needs a selector with strictly smaller maximum on every hypothetical
nonterminal positive integer 3x+1 cycle.
