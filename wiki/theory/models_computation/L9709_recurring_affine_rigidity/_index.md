---
name: theory/models_computation/L9709_recurring_affine_rigidity
title: "L9709: simultaneous recurring maps with only two-three denominators are phase shifts"
desc: "A minimum-label bound reduces all grouping lengths to exact signed and positive anchor traces and leaves three affine phase maps."
tags: []
sources: []
id: L9709
statement: "Let A=12 and B=123. Let H0 be a rational affine map whose two coefficients have reduced denominators supported on 2 and 3. Suppose that for some h,q>=1 there are positive exponent words t,u of respective types (2h,3h) and (3q,6q) with F_t composed with H0 equal to H0 composed with F_(A^h), and F_u composed with H0 equal to H0 composed with F_(B^q). Then H0 is exactly x, (3x+1)/2 or (9x+5)/8. These maps are source phase shifts and preserve the complete maximum of any closed ordinary source to which the identities apply. This classifies these functional identities, not ordinary cycles or maps with other denominators or source-dependent states."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:12:01Z
---

# L9709: simultaneous recurring maps with only two-three denominators are phase shifts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9709_recurring_affine_rigidity/_proof|_proof]]: A minimum-label bound reduces all grouping lengths to exact signed and positive anchor traces and leaves three affine phase maps.

***

The [[theory/models_computation/L9709_recurring_affine_rigidity/_proof|proof gives the full argument with its hypotheses]].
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
