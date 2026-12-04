---
name: theory/models_computation/L9619_signature_count_deficit
title: "L9619: fixed-signature numerator count is below the cycle divisor"
desc: "fixed-signature numerator count is below the cycle divisor."
tags: []
sources: []
id: L9619
statement: "Using the effective separation estimate |log2(3)-p/k|>1/(360*k^(143/10)) for all integers p and positive k, for every k>=18 and integer p with 2^p>3^k one has binomial(p-1,k-1)<2^p-3^k. For k>=2 the only exceptions are (p,k)=(5,3),(8,5),(27,17). The infinite tail consumes the published-source qualification of L328. This is a cardinality statement, not an exclusion of zero residues or a no-cycle theorem."
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9619: fixed-signature numerator count is below the cycle divisor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9619_signature_count_deficit/_proof|_proof]]: fixed-signature numerator count is below the cycle divisor.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_proof.md) supplies the derivation or counterexample.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only its effective separation estimate]]; its derivation from the published Rhin proposition is retained with that source qualification. The transcendence estimate is not independently re-derived here.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
