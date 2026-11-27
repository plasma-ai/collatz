---
name: theory/g2_divergence/L4539_finite_algebraic_transport_rigidity
title: "Finite nonvertical algebraic covers force normalized merger"
desc: "An exact normalized affine path on a word-complete tape cannot avoid identity inside a fixed finite nonvertical algebraic cover, even at unbounded height."
tags: []
sources: []
id: L4539
statement: |
  Fix an odd integer Q>1, c in {-1,1}, and a finite union Gamma of
  algebraic plane curves over the rationals with no vertical irreducible
  component. At rational states (A,B), require A>0 to be a 2-adic
  unit and B to be a 2-adic integer. On input e in {0,1} use
  delta=(e+B) mod 2, A'=Q^(delta-e)A,
  B'=(Q^delta B+c delta-c e A')/2.
  Every path staying in Gamma whose input tape contains every finite
  binary word reaches (1,0), and stays there. In a literal synchronous
  affine transport this gives a shared endpoint. Coefficient heights
  need not be bounded. Nonverticality and one fixed finite curve
  family remain hypotheses.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# Finite nonvertical algebraic covers force normalized merger

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_proof|_proof]]: An exact normalized affine path on a word-complete tape cannot avoid identity inside a fixed finite nonvertical algebraic cover, even at unbounded height.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or whole-target proof is asserted.

The theorem also holds for signed ternary and positive quinary controls. It supplies no original source payment. Vertical components, infinite families and pointwise nonexact relations are outside its scope.

**Dependency role.** The proof derives finite closed-state rigidity directly, without an external classification of commuting maps.

## How to verify

Read the [argument](_proof.md), then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|exact replay]]. Finite tests check
identities and witnesses; the quantified conclusion rests on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] retains the original-source
and whole-future obligations that remain open.
