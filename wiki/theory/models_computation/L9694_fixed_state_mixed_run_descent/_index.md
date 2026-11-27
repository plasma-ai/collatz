---
name: theory/models_computation/L9694_fixed_state_mixed_run_descent
title: "L9694: fixed native states admit exactly three long run types"
desc: "One pair of affine cut states supports mixed A-run lengths 2, 3 and 4, strict complete inverse descent, and an exact obstruction to every longer single-B run."
tags: []
sources: []
id: L9694
statement: "Put A=(1,2), B=(1,2,2), H=AB, L_j=A^j B, H_0(x)=(62377x-43027)/69984, H_1(x)=(62377x-48859)/52488. For j>=2, positive words with affine maps H_0 F_(L_j) H_s^(-1), s=0,1, exist for both states exactly when j is 2, 3 or 4; their words are the six explicit rows in the proof. Together with (0,H)->(AA,1) and (1,H)->(BA,1), these rows define a complete two-state transducer on H,L_2,L_3,L_4, with state 0 after any L_j and state 1 after H. Every mixed cyclic input containing H and at least one L_j, with positive conductor, has an output of the same type and strictly greater whole rational maximum. If U is the largest input cut and U=F_(L_j)(x), the input maximum is (16U-4)/3 and output production number 2j-1+s on that transition is (16U-4)/3+(53248/177147)(U-F_(L_j)(319/13)), with x>319/13. If an ordinary image has such a closed inverse parse, the inverse is ordinary exactly when one inverse cut is integral; coprimality of 62377 with its full decoded conductor is sufficient. Whenever ordinary, the inverse is nonterminal and strictly decreases the whole maximum."
status: proved
tier: 0
depends_on: [L9693]
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:45:22Z
---

# L9694: fixed native states admit exactly three long run types

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9694_fixed_state_mixed_run_descent/_proof|_proof]]: Eight exact word identities, one charged production per long run, and a forced numerator recurrence prove the fixed-state classification and descent.

***

The [_proof.md](_proof.md) holds both cut maps fixed. Thus different run
lengths can occur in the same decoded cycle. Its exact peeling argument
excludes every $j\geq5$ for these maps, not for arbitrary state maps.

**Dependency role.**
[[theory/models_computation/L9693_parametric_native_inverse_descent/_index|L9693 supplies the r=2 base states and the closure-integrality argument]].
The additional four words and their charged productions are displayed
explicitly here. This does not combine incompatible state maps from
separate parameter choices.

**Standing.** Author-recorded tier 0, with no independent or formal
verification. The conditional supplier is complete on its specified
block alphabet, not on arbitrary ordinary sources.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence verifies all eight identities, the charged productions, the finite peeling exceptions and mixed rational witnesses]].
The unbounded exclusion uses the symbolic recurrence in the proof.

## Roadmap

No author-proof obligation remains for the stated fixed-map theorem.
The [[research/models_computation/native_offset_descent/inverse_covers/_index|global selector and resonant ordinary residues]]
remain open; the new words establish a strict enlargement of one
sufficient image language.
