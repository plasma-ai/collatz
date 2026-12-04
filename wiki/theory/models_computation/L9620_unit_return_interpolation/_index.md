---
name: theory/models_computation/L9620_unit_return_interpolation
title: "L9620: ordinary unit return rows need not interpolate monotonically"
desc: "ordinary unit return rows need not interpolate monotonically."
tags: []
sources: []
id: L9620
statement: "For each fixed length p and odd-step count k with 1<=k<=p, assign to every binary word w of that signature its least positive unit parity seed r in(0,2^p) and its native endpoint F_w(r). Ordered by the seed r, the endpoints are nondecreasing and the difference of any two endpoints is at most the corresponding seed difference."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9620: ordinary unit return rows need not interpolate monotonically

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9620_unit_return_interpolation/_refutation|_refutation]]: ordinary unit return rows need not interpolate monotonically.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_refutation.md) supplies the derivation or counterexample.

**Dependency roles.** Both counterexamples are direct finite positive-integer shortcut trajectories.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
