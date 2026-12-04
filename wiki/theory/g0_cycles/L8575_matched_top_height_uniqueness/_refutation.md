---
name: theory/g0_cycles/L8575_matched_top_height_uniqueness/_refutation
desc: "Equal actual top coefficients and units do not force equal lower heights."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8575_matched_top_height_uniqueness/_refutation

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

At K=15601,E=24727, the retained word_4 input gives

    T1=21x139-85x162+64x231,
    T2=9x148-73x169+64x231.

The height triples are (31,33,39) and (30,33,39). Both forms have positive value and actual branches (v2(DT),v3(DT))=(1,4). Their only shared label is 231, with coefficient 64. Their lower heights disagree. The norm gap is not close; closeness is absent from the refuted hypothesis. The exact input is retained under evidence/assets/word_4.json and rebuilt by evidence/util/height_witness.py.

The repair is [[theory/g0_cycles/L8571_repunit_quotient_classification/_index|the full repunit classification, including its Q=1 divisor family]].
