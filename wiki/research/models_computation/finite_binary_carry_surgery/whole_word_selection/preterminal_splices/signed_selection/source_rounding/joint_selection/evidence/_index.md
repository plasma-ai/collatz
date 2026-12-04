---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence
title: "Evidence for joint source selection"
desc: "Exact arithmetic, complete finite source joins and counterexamples with all required inputs retained."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# Evidence for joint source selection

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

The default run executes eight groups: exact signature counts through 4000
and the tail base; paired and whole-arc identities; the unpaid cofactor
counterexample; the full two-site join and symbolic seed cost; the source-only
construction and all eight native controls; complete doubled-signature
enumeration for the proper-conductor1907 source; centred-height and unit
return counterexamples; and the five declared bounded rank-distance tests.

The literal words and expected complete outputs are in util/fixtures.py.
All phases, divisors and residue joins are reconstructed using integers and
Fraction arithmetic. Canonical seed exponents are lifted modulo powers of 3;
large seed comparisons use exact affine expressions in 2^e. Every failure
remains active under python -O. There is no cached success, private input,
network dependency, or supplied target library in the source-only search.

The entry point provides author evidence for [[theory/models_computation/L9616_whole_arc_joint_divisibility/_index|L9616]], [[theory/models_computation/L9617_source_derived_doubled_splice/_index|L9617]], [[theory/models_computation/L9618_native_doubled_height_selector/_index|L9618]], [[theory/models_computation/L9619_signature_count_deficit/_index|L9619]], [[theory/models_computation/L9620_unit_return_interpolation/_index|L9620]], [[theory/models_computation/L9621_centred_payment_height/_index|L9621]].
It proves no universal unit supplier, does not verify Rhin's published
transcendence estimate, and awards no independent verification tier.
