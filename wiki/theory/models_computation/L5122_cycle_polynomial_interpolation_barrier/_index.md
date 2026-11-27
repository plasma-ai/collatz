---
name: theory/models_computation/L5122_cycle_polynomial_interpolation_barrier
title: "L5122: local polynomial interpolation characterizes the trivial integer cycle"
desc: "Every hypothetical nontrivial positive integer shortcut cycle has two labels equal modulo three with unequal successor residues."
tags: []
sources: []
id: L5122
statement: "For any finite cycle C of distinct positive integers under the shortcut Collatz map T, the following are equivalent: C={1,2}; there exists F in Z_3[X] with F(x)=T(x) for every x in C; and x=y mod 3 implies T(x)=T(y) mod 3 for every x,y in C. Here Z_3 is the ring of 3-adic integers."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# L5122: local polynomial interpolation characterizes the trivial integer cycle

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5122_cycle_polynomial_interpolation_barrier/_proof|_proof]]: Positive integer descent forces consecutive odd steps, whose ending even label contradicts reduction modulo three.

***

The [proof](_proof.md) combines polynomial nonexpansion, a required run of
at least two odd labels, and the literal residue of (3x+1)/2. It is an
author-recorded elementary proof, tier 0, independent of any theorem on
polynomial cycle periods. The equivalence does not assert that every
positive integer cycle has an interpolant or compatible residue map.

## Scope and verification

The cycle consists of original positive integer labels with their literal
shortcut successors. Arbitrary rational labels, transformed coordinates,
and the odd-only accelerated map are outside this statement. The proof
uses that every label of a nontrivial positive integer cycle is greater
than one. Read the complete proof; no finite search is needed for it.

The [[research/models_computation/integer_geometry_transfers/polynomial|interpolation analysis]]
retains the four comparison cycles, rational witnesses, affine and iterate
repairs, and the separate odd-only question. Its exact checker is supporting
evidence for those examples, not the proof of this universal equivalence.

## Roadmap

The equivalence is closed at author standing. A construction providing
full-cycle interpolation would itself settle the whole no-cycle target;
the published polynomial period theorem supplies no such construction.
The odd-only supplier remains unproved with its stated conditional consumer.
