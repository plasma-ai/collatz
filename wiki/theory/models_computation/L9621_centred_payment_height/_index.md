---
name: theory/models_computation/L9621_centred_payment_height
title: "L9621: centred full-divisor payment does not guarantee a height cap"
desc: "centred full-divisor payment does not guarantee a height cap."
tags: []
sources: []
id: L9621
statement: "Let w be a positive ordinary shortcut 3x+d source of signature(p,k), with d positive odd, D=2^p-3^k>0 and maximum M. Put H=2^p+3^k. If u,v have that same signature and S_u=S_w+H*t, S_v=S_w-H*t for some nonzero integer t, then the ordinary doubled cycle uv has complete maximum at most M."
status: refuted
tier: 0
depends_on: [L9617]
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9621: centred full-divisor payment does not guarantee a height cap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9621_centred_payment_height/_refutation|_refutation]]: centred full-divisor payment does not guarantee a height cap.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_refutation.md) supplies the derivation or counterexample.

**Dependency roles.** [[theory/models_computation/L9617_source_derived_doubled_splice/_index|L9617 supplies the exact complete paired integrality test]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
