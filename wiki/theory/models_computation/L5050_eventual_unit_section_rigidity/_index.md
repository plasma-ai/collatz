---
name: theory/models_computation/L5050_eventual_unit_section_rigidity
desc: Eventual equality of the two unit ternary sections of a shortcut invariant forces constancy on all positive indices.
tags: []
sources: []
id: L5050
statement: |
  Let A be a set and f:Z_{>0}->A satisfy f(2n)=f(n) for every n>=1
  and f(2n+1)=f(3n+2) for every n>=0. If there is N>=0 such that
  f(3n+1)=f(3n+2) for every integer n>=N, then f is constant.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5050_eventual_unit_section_rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5050_eventual_unit_section_rigidity/_proof|_proof]]: Exact prefix identities, overlapping binary and ternary cylinders, and an expanding index map prove the eventual rigidity implication.

***

## Statement and significance

An exact equality of the two unit ternary sections on a tail forces the
entire positive-index invariant to be constant. Values need not be Boolean
or numerical. Equality outside a set of density zero is not the hypothesis.

The [proof](_proof.md) first obtains invariance under binary and ternary
prefix deletion on a tail. Overlapping prefix intervals force that tail to
be constant, and an exact expanding index relation propagates the value to
every index.

This is an eventual version of the everywhere unit-section consumer in
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975]].
The argument below is self-contained and does not consume L975 as a premise.
The [[research/basin_section_rigidity/_index|exact-section research sketch]]
uses this result as an alternative consumer; obtaining its hypothesis for
the actual bad-set indicator remains equivalent to Collatz convergence.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean warrant is
claimed. Verification consists of the exact index identities and the
prefix-overlap argument in the proof; no finite numerical test certifies
the arbitrary tail hypothesis.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] supplies the context of exact sequence sections and their rigidity.

## Roadmap

The stated implication has no remaining author proof gap. Supplying eventual
unit equality is a separate open link in the linked research sketch.
