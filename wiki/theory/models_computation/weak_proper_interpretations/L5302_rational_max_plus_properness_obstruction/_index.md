---
name: theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction
desc: "Signed rational tropical recurrence contradicts properness at a minimum zero-rate exit configuration."
tags: []
sources: []
id: L5302
statement: |
  Assume the Boolean support, component minimum-rate, digit-window, and finite positive-integer matching premises of L1201 Sections B--F in the specializations stated in the proof. No finite max-plus automaton with rational finite binary digit weights, arbitrary fixed real finite boundary weights, and possible minus-infinity entries can be finite on every binary word, weak under every positive shortcut step n >= 2, and uniformly proper with binary word length.
status: proved
tier: 0
depends_on: ["L1201"]
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/_proof|_proof]]: Finite integer normalized controls, simultaneous return balancing, and the signed zero-rate contradiction.

[[theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence/_index|evidence/]]: Exact finite sparse-marker, centered-return, and simultaneous-component tests.

[[theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/nonnegative_case|nonnegative_case]]: A positive block forces positive typical rate in a nonkilling nonnegative tropical component.

***

## Scope and dependency roles

The automaton is evaluated on digits below the actual leading 1. Its scalar
is finite on every word; this rules out empty exit sets. Weakness is required
only as V(b(Tn)) <= V(b(n)) for n>=2, so every full weak YAH interpretation
would satisfy the hypothesis.

[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 supplies the support permutations, common component rates, and matched expanding finite integral families]].
The [proof](_proof.md) states these interfaces, transports the value estimates
by shifting signed weights, and gives a simultaneous integer return-word
argument at zero rate. Its [nonnegative specialization](nonnegative_case.md)
has a simpler positive-block argument.

## Standing

Author-recorded conditional proof, tier 0. The finite-control, simultaneous
balancing, and exit-transport arguments have no independent adversarial review.
Their all-dimensional scope should be scrutinized before using this exclusion
to close further certificate families. No arbitrary-real max-plus conclusion
is asserted.

## How to verify

Read the proof and its named L1201 sections. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/evidence/main.py`.
The deterministic exact tests stress sparse markers, centered return powers,
and simultaneous components; they are finite checks, not the proof.

## Roadmap

The conditional argument is complete as recorded; independent scrutiny of
its support and renewal interfaces remains outstanding. The real-weight
extension needs a replacement for finite normalized control, as
[[theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/_index|the algebraic counterexample shows]].
