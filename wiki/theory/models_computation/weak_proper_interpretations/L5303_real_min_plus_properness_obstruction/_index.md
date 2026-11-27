---
name: theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction
desc: "Positive cycles and matched min-plus value estimates exclude weak proper min-plus automata."
tags: []
sources: []
id: L5303
statement: |
  Assume the Boolean support, component minimum-rate, digit-window, and finite positive-integer matching premises of L1201 Sections B--F in the specializations stated in the proof. No finite min-plus automaton with arbitrary real finite binary digit and boundary weights and possible plus-infinity entries can be finite on every binary word, weak under every positive shortcut step n >= 2, and uniformly proper with binary word length.
status: proved
tier: 0
depends_on: ["L1201"]
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/_proof|_proof]]: Positive-cycle properness, path-compatible min-plus bounds, and finite integer expansion.

[[theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence/_index|evidence/]]: Exact finite min-plus product bounds and potential transformations.

***

## Scope and dependency roles

The binary scalar is finite on every word. Properness is uniform with word
length and weakness concerns actual positive shortcut steps.
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 supplies support transport, component rate estimates, digit windows, and matched finite integer segments]].
The [proof](_proof.md) re-derives the starting upper bound and ending lower
bound for min-plus. Merely negating a max-plus scalar reverses weakness and
would not prove this result.

## Standing

Author-recorded conditional proof, tier 0. No independent review or formal
verification is asserted. The direction-sensitive comparisons and support
compatibility require adversarial scrutiny before downstream reliance.
Rational approximation is used for component rates only; it is not claimed
to preserve rewrite inequalities.

## How to verify

Read the proof, especially the same-marker exit and the fixed-partition lower
bound. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence/main.py`.
Its exact checks cover product-entry inequalities and change of vertex
potentials, not the asymptotic arithmetic matching.

## Roadmap

No gap is claimed in the conditional argument. Independent scrutiny of its
new comparison and the upstream premises is still outstanding; the
[[research/models_computation/weak_proper_interpretations/_index|whole-target construction]]
remains open in other representation classes.
