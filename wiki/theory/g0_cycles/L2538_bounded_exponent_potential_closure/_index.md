---
name: theory/g0_cycles/L2538_bounded_exponent_potential_closure
desc: "Bounded exponent potentials parametrize every same-total literal target; forced edits decide strict source-height feasibility before the whole-conductor test."
tags: []
sources: []
id: L2538
statement: |
  Let a be a positive exponent word of length K and sum A with
  D=2^A-3^K>0. Its rational unit-forcing cycle has phases x_i=rho_i/D,
  maximum M, and G=gcd(D,rho_0). If the forward arc from i to j has
  length l in {0,...,K-1} and exponent sum E(i,j), put
  W_ij=3^(K-1-l)2^E(i,j). For every integer vector r>=0 such that
  b_i=a_i+r_(i+1)-r_i>=1, the values
  y_i=sum_j W_ij 2^r_j/(D 2^r_i) form the positive literal cycle of b.
  Every positive word b with totals (K,A) has a unique such potential
  normalized by min r=0, with max r<=A-K. Its conductor divides the
  source conductor exactly when sum_j W_0j 2^r_j=0 modulo the entire G.
  In the box [0,A-K]^K, above any prescribed lower vector, repeatedly
  enforce r_(i+1)>=r_i+1-a_i and increase r_i whenever y_i>=M. Cap
  failure certifies no feasible extension; otherwise this returns the
  componentwise least vector satisfying all adjacency and strict-height
  inequalities. Single-coordinate increases followed by this closure
  reach every feasible vector. For a primitive nontrivial ordinary
  source, a feasible vector satisfying the whole-G congruence gives a
  nontrivial ordinary target of lower original rank (primitive odd
  period, maximum). Existence of such a vector is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2538_bounded_exponent_potential_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2538_bounded_exponent_potential_closure/_proof|_proof]]: Positive cyclic forcing gives literal target equations, bounded complete coordinates, whole-conductor equivalence and least forced height closure.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves literal closure, complete bounded
parametrization, the full prime-power conductor criterion and the
forced-height algorithm. It does not prove nonemptiness after the
arithmetic filter.

This removes the block-grammar restriction from the finite operation
in [[theory/g0_cycles/L2537_monotone_height_edit_closure/_index|L2537]].
The new coordinates also give actual bounded carries and simultaneous
relations among the original source phases. Coefficients in those
relations may have denominator D; the congruence cannot be omitted.

**Verification.** The
[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|shared exact evidence]]
compares forced closure with complete small cells, enumerates all
817190 words in the retained (15,24) cell, and checks an original-rank
repair after exhausting a 764411904-choice rotation dictionary.
From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/evidence/main.py --only potentials`.

## Roadmap

The conditional operation is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/_index|whole-determinant selector]]
remains open on least hypothetical ordinary sources. Rational class
minima and failures of smaller dictionaries do not refute that input.
