---
name: theory/models_computation/L9601_finite_pure_physical_returns
title: "L9601: finite pure physical returns from a complete source"
desc: "All odd source phases and a finite ordinary translation range give exact pure-return trials with full integrality, complete height descent and unit nonterminality, without an equal-density restriction or a nonemptiness claim."
id: L9601
statement: "For a nonterminal positive integer shortcut 3x+1 cycle let X be its minimum, N its largest odd phase, M=(3N+1)/2 its complete maximum, and k its number of odd phases in the supplied display. Put R=min(X-1,(N-1)/2). At each odd source phase n_i and every integer b in [-R,R], factor n_i-b=2^e y with y odd. Retain only 1<y<N, iterate the literal odd map inside 0<z<N, and accept exactly a first repetition of the initial y. At most k(2R+1) seeds and (N-1)/2 distinct odd labels per trial decide this entire family. Every acceptance gives a nonterminal positive integer target with every shortcut phase below M and full identity (2^q-3^l)y=S(v), with no density restriction. No accepted seed is asserted to exist. At offset 5 the source word 111111011101101001011110000 and target 11010 have types (27,17) and (5,3), complete maxima 4162 and 58, normalized minima 187/5 and 23/5, and pure seed (187-5*19)/4=23. They satisfy 4*5077565*23=5*(189900931-19*5077565). For this native comparison the trial is y=oddpart(n_i-5b), retaining 1<y<2773 and strict complete cap 4162. All maximum-anchor trials |b|<=36 in this normalized-translation family lack pure returns, whereas the same range over all odd source phases has 18 pure returns. The complete graph below 4162 has no cycle of source density at any winding."
status: proved
tier: 0
depends_on: [L9600]
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:47:16Z
---

# L9601: finite pure physical returns from a complete source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9601_finite_pure_physical_returns/_proof|_proof]]: Finite ordinary labels decide pure returns, their initial odd value excludes the unit terminal cycle, and exact native graphs separate physical closure from equal-density closure.

***

**Standing.** Author-recorded conditional decision and descent theorem,
with the complete [proof](_proof.md) and exact finite native certificate.
There is no proof of universal seed nonemptiness or of the cycle target.
The native example is not divided by its offset to obtain a unit source.

**Dependency roles.**
[[theory/models_computation/L9600_full_affine_word_transfer/_index|L9600 supplies full-divisor transfer for the pure and eventual affine word identities]].
The finite physical construction itself uses ordinary native labels.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|whole-source sketch]]
states the exact open supplier. The
[[theory/models_computation/L9590_finite_ordinary_error_carries/_index|finite ordinary-error collar]]
is a comparison family whose closed states require zero exponent drift;
that restriction is not used here.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py

The evidence reconstructs all phases, both full-modulus identities,
the complete normalized seed domains, and every vertex in the stated
bounded graphs. Its finite coverage does not imply a universal supplier.

## Roadmap

- [x] Finite complete pure-return decision and conditional unit descent.
- [x] Native type-changing witness with both normalized minima above 3.
- [ ] Force a successful seed using one source's literal D|S and high boundary.
