---
name: theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer
desc: "Weak proper values on finite mixed-base numerals imply bounded positive shortcut orbits."
tags: []
sources: []
id: L5300
statement: |
  Let the eleven rules on canonical words LwR be the six binary/ternary carries, the three leading rules, and fR -> R, tR -> 2R specified in the proof. If a finite real scalar V is nonincreasing at every canonical rule occurrence and min_{w in {f,t}^m} V(LwR) tends to positive infinity as m tends to infinity, every positive integer orbit of T(n)=n/2 for even n and (3n+1)/2 for odd n is bounded. Conversely, boundedness of every such orbit implies the existence of a weak, proper, integer-valued function on all canonical words, without an asserted effective finite representation.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_proof|_proof]]: Literal mixed-base simulation and the properness bound for one positive integer orbit.

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence/_index|evidence/]]: Exact finite mixed-base simulation and cyclic soundness controls.

***

## Conventions and significance

A canonical numeral is LwR, with the initial value 1, binary digits f,t
acting as x -> 2x,2x+1, and ternary digits d acting as x -> 3x+d.
Properness is uniform over all binary words of a given length. Finite
weights along selected pumps or an average over words do not suffice.

The [proof](_proof.md) gives literal simulation, the boundedness consumer,
and the class-free semantic converse. The converse is an existence statement;
it supplies no finite certificate algorithm. The eleven rules are re-derived
from [[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu--Aaronson--Heule's mixed-base simulation]]
(CADE 2021, Section 3.2), without importing a termination claim.

## Standing

Author-recorded, tier 0. No independent review or formal verification is
asserted. Boundedness of the Collatz orbits remains open because the required
finite interpretation has not been constructed.

## How to verify

Read the proof. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence/main.py`.
The exact finite checks cover literal numeral steps and the cyclic controls;
they do not establish boundedness of untested orbits.

## Roadmap

No mathematical gap remains in the conditional consumer. The
[[research/models_computation/weak_proper_interpretations/_index|construction sketch]]
requires both contextual weakness and uniform properness in one finite object.
