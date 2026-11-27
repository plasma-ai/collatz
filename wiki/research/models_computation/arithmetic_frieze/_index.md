---
name: research/models_computation/arithmetic_frieze
title: "Arithmetic friezes and native cycle return"
desc: "A finite integral cycle embedding, enlarged exchange constructions, and the unresolved decoder to a smaller integer cycle."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# Arithmetic friezes and native cycle return

[[research/models_computation/_index|..]]

[[research/models_computation/arithmetic_frieze/auxiliary_returns|auxiliary_returns]]: Prime-local integrality, identity returns, terminal overshoot and exact failures of local-unit and coupled-gate decoders.

[[research/models_computation/arithmetic_frieze/embedding|embedding]]: The explicit finite LP pattern preserves literal integer cycle equations but has no smaller-cycle literal-variable decoder.

[[research/models_computation/arithmetic_frieze/evidence/_index|evidence/]]: Exact symbolic mutation checks, complete native controls, finite seam eligibility and unbounded-coordinate local Plucker refutations.

[[research/models_computation/arithmetic_frieze/geometric_tests|geometric_tests]]: Exact restricted gluing obstructions and the distinction between geometric holonomy and telescoping changes of basis.

[[research/models_computation/arithmetic_frieze/seam_repairs|seam_repairs]]: Exact closure and valuation conditions isolate the failed native return and the input needed for a period-changing repair.

[[research/models_computation/arithmetic_frieze/source_scope|source_scope]]: Selected frieze theorem hypotheses, explicit LP mutation rules, and a conditional Laurent input with no imported cycle conclusion.

***

The target is exclusion of every nonterminal positive integer 3x+1 cycle
(L526). Assume such a cycle exists and select one of least whole maximum.
The proposed contradiction is to embed its literal arithmetic in an integral
exchange object, mutate that object, then decode a strictly smaller positive
integer nonterminal cycle. Auxiliary seeds may change every original label
and dyadic exponent. The decoder must verify all native valuations and the
closing edge; an auxiliary unit or smaller auxiliary maximum is insufficient.

The finite integral embedding is explicit, but its literal-variable decoder
cannot produce the needed new cycle. Enlarging the exchange inventory gives
actual transfers between native 5x+1 control cycles. The proposed uniform
return operations nevertheless fail at exact divisors. There is no claimed
proof or refutation of cycle exclusion, and no established strict weakening
of that target at the remaining step.

## Complete argument and standing

| Link | Mathematical obligation | Standing |
|---|---|---|
| 1 | Choose a least-maximum nonterminal integer cycle if one exists. | Well-ordering; conditional on existence. |
| 2 | Preserve every literal equation 3x+1=2^a y, including closure, in one integral object. | L5620 constructs a finite cyclic LP pattern with all variables positive integral. |
| 3 | Decrease the maximum of some auxiliary cluster. | Available, but L5621 proves that reading only its variables cannot decode a smaller cycle. |
| 4 | Enlarge the object while retaining integrality. | Explicit seeds and a prime-cover lemma; global integrality conditional on the general LP Laurent property. Global positivity is open. |
| 5 | Make a complete mutation sweep return to native cycle data. | GAP: the tested returns are identities or have explicit nonnative divisors. L5622 blocks a particular decreasing terminal exit. |
| 6 | Decode a positive integer nonterminal cycle with smaller whole maximum. | GAP: L5623 gives a faithful one-seam decoder under an exact divisor, but L5624 excludes its unit shift and a finite range of all integer shifts. |
| 7 | Contradict the chosen minimum. | Follows if links 5 and 6 are supplied; they are not supplied. |

The combination of the last two gaps is a cycle-descent assertion strong
enough to prove the target. Vacuity in the absence of source cycles makes
an unrestricted universal descent statement equivalent to cycle exclusion.
No independent referee has certified a weaker keystone here.

The [[research/models_computation/arithmetic_frieze/embedding|finite embedding and literal decoder obstruction]]
give the precise object. The
[[research/models_computation/arithmetic_frieze/auxiliary_returns|enlarged constructions and complete sweep failures]]
retain the best same-object repairs. The
[[research/models_computation/arithmetic_frieze/seam_repairs|native seam calculation]]
isolates the arithmetic divisor and a possible trajectory-based successor.
The [[research/models_computation/arithmetic_frieze/geometric_tests|geometric tests]]
state their limited scope, and the
[[research/models_computation/arithmetic_frieze/source_scope|source record]]
separates definitions and conditional inputs from inapplicable unitarity
theorems.

## Controls and ordinary integrality

The complete native 3x-1 controls have odd cycles (5,7) and
(17,25,37,55,41,61,91), with shortcut maxima 10 and 136. Their literal
unit is -1. The native 5x+1 controls are (13,33,83) and (17,43,27),
with shortcut maxima 208 and 108. They satisfy positive-unit hypotheses
and are excluded only by explicit coefficient-3 estimates, never by
generic positivity. The rational 3x+1 cycles (19,31,49)/5 and (5,11)/7
test algebraic identities but do not supply positive integer transfers.

For a 3x+1 integer cycle with largest odd label M, the whole shortcut-map
maximum is (3M+1)/2 and the whole unshortened maximum is 3M+1. Thus a
strict reduction of the entire odd maximum would reduce either convention.
No decrease at a chosen auxiliary slot establishes that reduction.

All claims are author-recorded tier 0. The shared
[[research/models_computation/arithmetic_frieze/evidence/_index|exact evidence driver]]
reconstructs controls, full small-rank exchange patterns, complete proposed
sweeps, geometric witnesses and finite obstructions. Its finite checks do
not prove a universal positive integer return theorem.
