---
name: theory/models_computation/L7600_expanding_periodic_local_order
title: "Expanding periodic points obstruct locally numerical Collatz orders"
desc: |
  A transitive relation containing every nonterminal shortcut Collatz edge
  must reverse numerical order arbitrarily close to every expanding
  periodic 2-adic point. These points are dense, excluding finite-centre
  valuation keys with numerical tie-breaking.
tags: []
sources: []
id: L7600
statement: |
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, and let R be a
  transitive relation on the positive integers with R(n,T(n)) for every
  n>1. For a parity word w of length L with k odd steps and 3^k>2^L,
  write its affine iterate as F(x)=(3^k*x+C)/2^L and put
  rho=C/(2^L-3^k) in Z_2. For every h>=0 there exist positive integers
  x<y with x congruent to y congruent to rho modulo 2^h and R(x,y).
  The set of such expanding periodic points rho is dense in Z_2.
  Consequently R cannot be locally numerical at any of these points,
  where locally numerical means that some such residue neighbourhood
  contains no accepted pair x<y.
status: proved
tier: 0
lean: Collatz.L7600.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Expanding periodic points obstruct locally numerical Collatz orders

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7600_expanding_periodic_local_order/_proof|_proof]]: Positive representatives near expanding periodic points force increasing accepted pairs; density excludes finitely many local centres.

***

The relation need not be total, well founded, or automatic. The conclusion
already follows from transitivity and inclusion of every edge with source
greater than one, including \(2\to1\). The point \(\rho\) is a
2-adic parameter used to choose finite positive integers; it is not a
permitted orbit start in the conclusion.

The [proof](_proof.md) also excludes comparisons based on finitely many
2-adic agreement depths and a fixed residue, with numerical descent whenever
those keys tie. This covers the finite-centre and bounded-offset candidates
in the
[[research/models_computation/automatic_order_exploration/constructions/_index|construction tests]].
The density conclusion supplies the expanding pair used in
[[theory/models_computation/L7601_endpoint_window_order_obstruction/_index|L7601's endpoint-window obstruction]].

**Standing and verification.** Author-recorded proof, tier 0. The
declaration named in the `lean:` field, `Collatz.L7600.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded. Read the residue argument and
the choice of a sufficiently large positive representative in the proof.
The linked research evidence exercises periodic-prefix constructions for
the target and both cousin maps; those finite checks are diagnostics, not
a premise.

## Roadmap

The stated local obstruction is closed at author standing. It supplies no
obstruction to a general synchronous automatic relation that is not locally
numerical at the expanding periodic points.
