---
name: theory/models_computation/L7705_finite_colour_core_obstruction
title: "Finite-colour local monotonicity cannot rank the odd and EOO blocks"
desc: "One prepaid finite integer chain defeats every endpoint rank eventually nondecreasing in each fixed affine-valuation and finite-colour cell."
id: L7705
statement: "Let U be the positive integers coprime to three. Fix finitely many integer affine forms a_i n+c_i with a_i nonzero, a positive modulus M, and any finite-valued function chi on U. Suppose F:U->[0,infinity) is eventually nondecreasing in numerical order on each cell with fixed tuple (v3(a_i n+c_i))_i, residue n mod M, and colour chi(n), ignoring the finitely many affine zeros. Then it is impossible that F(O(n))<=F(n) for every legal O step and F(Q(n))<F(n) for every legal Q=EOO block on U. In particular no nonnegative function polynomial in n on every such cell can satisfy these inequalities; the same obstruction holds for finite lexicographic tuples of such nonnegative coordinates. Any all-edge rank weak on both parity kinds and strict on one kind would satisfy the forbidden inequalities."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# Finite-colour local monotonicity cannot rank the odd and EOO blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7705_finite_colour_core_obstruction/_proof|_proof]]: Expanding O^jQ blocks avoid finitely many centres while preserving prepaid parity precision, fixed valuations, and congruences.

***

Here \(O(n)=(3n+1)/2\) has its literal odd guard, and
\(Q=EOO\) is \(Q(n)=(9n+10)/8\) with all three parity guards.
Every source is greater than one. The modulus is fixed but arbitrary;
the colour may inspect the whole word and need not be computable.
For negative affine values, \(v_3\) means the valuation of the absolute
value. Only the finitely many affine zeros are omitted from the cells.

The proof uses \(O^jQ\), whose rational fixed point avoids any specified
finite set of affine zeros. A single ordinary integer prepays enough
binary precision for more repetitions than there are colours. Two
increasing endpoints then lie in the same complete cell, contradicting
the required decrease.

**Polynomial scope.** Fixing the valuations makes finitely many affine
cores, weighted cores \(2^{v_3(x)}\operatorname{core}_3(|x|)\), their
nonnegative differences for positive forms, and the valuations themselves
affine or constant in \(n\) for all sufficiently large \(n\).
Polynomials in these coordinates, with coefficients of either sign,
are covered if their values are nonnegative. Finite minima, maxima,
and finite lexicographic tuples are also covered. General matrix
products and arbitrary synchronous pair relations are not covered.

**Standing and verification.** The [finite-chain proof](_proof.md) is
author-recorded, tier 0. The
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|retained exact witnesses]]
replay concrete congruence and whole-word colour failures. They are
illustrations of the general proof, not a replacement for it.

## Roadmap

The stated class obstruction is closed at author standing. It does not
refute the target or assert nontermination of the \(O/Q\) subsystem.
The [[research/models_computation/automatic_order_compatibility/ternary_comparison|finite matrix and paired-cone construction]]
remains open outside these hypotheses.
