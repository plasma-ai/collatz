---
name: theory/models_computation/L5205_exchange_boundary_difference
title: "L5205: disjoint exchanges force a minimum boundary difference"
desc: "One layer of disjoint adjacent parity exchanges has a sign-preserving integer difference system; nonterminal unit integer pairs require boundary difference at least eight."
tags: []
sources: []
id: L5205
statement: "Suppose two positive integer shortcut 3x+1 cycles have aligned displayed parity words related by a nonempty layer of disjoint adjacent exchanges 10<->01, grouping each exchanged pair as one block and each untouched letter as a single block. At all block boundaries delta=n-n' is nonzero and has one sign. For eta=abs(delta), an even state maps to eta/2 or 3eta/2 and an odd state maps to floor((3eta+1)/4). Unless the cycles are terminal, every boundary magnitude is at least 8."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# L5205: disjoint exchanges force a minimum boundary difference

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5205_exchange_boundary_difference/_proof|_proof]]: Exact block subtraction preserves sign; forced small magnitude cycles are terminal, nonpositive, or have denominator thirteen.

***

Pairs are disjoint on the cyclic word; a cut may be chosen outside
them. The cycles need not have different underlying orbits, but their
aligned words differ. Internal phases of exchanged pairs are omitted
from the boundary system. Their differences may have the other sign.

**Standing.** Proved at author-recorded tier 0. The [proof](_proof.md)
decides only boundary cycles whose minimum is below 8. It neither
classifies all boundary cycles nor lifts them to integer Collatz cycles.

## Verification

Read the exact block updates and forced small orbits, then run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The denominator-13 rational pair and the 3x-1 control are reconstructed
with exact arithmetic. The rational pair has integer boundary differences
but fails the unit-integer-label hypothesis.

## Roadmap

The boundary system restricts
[[research/models_computation/finite_binary_carry_surgery/coupled_exchanges|one-layer exchange selection]].
Its even expansion eta -> 3eta/2 prevents treating it as the smaller
literal integer cycle needed for descent. Two layers escape the one-layer
hypothesis and have a retained nonunit-offset witness.
