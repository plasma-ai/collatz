---
name: theory/models_computation/L9618_native_doubled_height_selector
title: "L9618: native source size does not force doubled-signature descent"
desc: "native source size does not force doubled-signature descent."
tags: []
sources: []
id: L9618
statement: "Every primitive positive ordinary shortcut 3x+d cycle with positive odd d coprime to3, signature (p,k), D=2^p-3^k>0, primitive conductor d=D/gcd(D,S_source), p<2k and complete maximum M<2^p admits a positive ordinary cycle at that same offset, of displayed signature (2p,2k), with every phase strictly below M. Outputs whose least period is smaller than 2p are allowed."
status: refuted
tier: 0
depends_on: [L9617]
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9618: native source size does not force doubled-signature descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9618_native_doubled_height_selector/_refutation|_refutation]]: native source size does not force doubled-signature descent.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_refutation.md) supplies the derivation or counterexample.

**Dependency roles.** [[theory/models_computation/L9617_source_derived_doubled_splice/_index|L9617 proves complete balanced-half enumeration and the exact two-factor test]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
