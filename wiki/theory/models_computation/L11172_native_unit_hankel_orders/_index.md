---
name: theory/models_computation/L11172_native_unit_hankel_orders
title: "Cofinal unit Hankel orders at one native source"
desc: "Nonperiodicity of one ordinary orbit gives cofinally many unit native Hankel determinants and balanced useful module degrees."
tags: []
sources: []
id: L11172
statement: |
  For an infinite positive integer shortcut path with a in {3,5} and
  b in {-1,1}, write y_j=x_j/a^o_j. Eventual native periodicity,
  rationality of sum x_j X^j, rationality of sum y_j X^j, and eventual
  parity periodicity are equivalent. A nonperiodic path tends to infinity
  and has unbounded orders n where both det(x_(i+j+1)) and
  det(y_(i+j+1)), 0<=i,j<n, are units in Z_(2).
  At any nonzero order of either matrix, the complete module of L11171
  with M=2n-1 has both reduced pivot degrees n. Its nonzero differential
  remainder consequently has degree at most n-1 and contact 2n-2.
  The unit-order statement asserts neither adjacent unit orders nor a
  nonzero or odd cofactor head nor a quantitative useful-height bound.
status: proved
tier: 0
depends_on: ["L11171"]
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:16:00Z
---

# Cofinal unit Hankel orders at one native source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11172_native_unit_hankel_orders/_proof|_proof]]: An elementary finite-field Hankel argument and ordinary block integrality give cofinal units and balanced degrees.

***

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171 supplies the complete native identities and primitive divisibility]].

The [proof](_proof.md) establishes exactly the displayed statement.
The [[theory/models_computation/L11176_native_useful_height/_index|useful height supplier]] remains open; this result
does not exclude a divergent source or a nontrivial cycle.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/native_source_modules/evidence/_index|exact finite evidence]]
checks the retained native interfaces and all four signed/quinary control cycles.
No independent examination or Lean proof is claimed.

## Roadmap

The stated algebraic or selection result is complete. Its application still
requires the original-source height and occurrence obligations in the
[[research/models_computation/native_source_modules/argument|full argument]].
