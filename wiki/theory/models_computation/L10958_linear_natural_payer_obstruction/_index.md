---
name: theory/models_computation/L10958_linear_natural_payer_obstruction
title: "No linear-growth natural binary payer"
desc: "An additive path representation, rational-period frequencies and equal-matrix choices exclude all linear natural readers."
tags: []
sources: []
id: "L10958"
statement: "No finite nonnegative integer binary matrix representation f with f(1)=0 satisfies both f(n)>=f(oddpart(3n+1))+1 for every odd positive n>1 not divisible by 3 and f(n)=O(1+log n) on that domain. The obstruction includes terminal gates and nondeterministic regular contexts. Together with L10956, a finite natural payer must have polynomial binary-length growth of degree at least two; no degree-two or higher exclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L10954", "L10956", "L10957"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# No linear-growth natural binary payer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10958_linear_natural_payer_obstruction/_proof|_proof]]: Argument, imported premises, and exact scope.

[[theory/models_computation/L10958_linear_natural_payer_obstruction/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency roles.** [[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 supplies literal periodic lifts and their window counts]]; [[theory/models_computation/L10956_zero_exponent_natural_payers/_index|L10956 supplies modular collision coverage and the polynomial reduction]]; [[theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|L10957 supplies the complete-component killing lemma]].

The finite additive path representation uses [[../library/weber_seidl_1991_degree_ambiguity/_index|the published finite-ambiguity and degree criteria]]. Its entropy calculation includes the next state of a nondeterministic edge. This is a barrier to one representation class, not a solution of the conjecture.

**Standing.** Author-recorded, tier 0. No independent adversarial examination
or formal verification has been completed. Finite checks certify only their
stated finite subjects; the infinite conclusions rest on the proof and its
explicit premises.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer construction sketch]]
keeps the all-source payer and complete paying-cone obligations open.
The [proof](_proof.md) gives the argument; the
[evidence page](evidence/_index.md) gives the exact replay and its limits.
