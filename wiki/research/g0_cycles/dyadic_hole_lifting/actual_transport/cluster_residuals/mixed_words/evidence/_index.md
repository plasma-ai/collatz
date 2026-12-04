---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/evidence
desc: "Rebuilt exact rigidity, local word covers, resonant congruences and native controls."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-10-29T03:49:08Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/evidence

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/evidence/main.py

The default run rebuilds the complete declared finite arithmetic and word
certificates; there is no quick mode. Expected runtime is a few minutes.
It uses the shared Checker and optimized Python for every helper, so no
obligation disappears under -O. Helpers write only ignored output/.

The proof-bearing finite parts are the exact r<=200 rigidity search with
its separately stated unbounded d=e_L exception; the complete nonresonant
relative and closed content trees, retaining every upper word for a target;
the resonant eleven-leaf and fourteen-letter cylinder covers; and its
five eight-bit numerator obstructions. The full transducer is reconstructed
before its graph is checked. Alternative finite-defect identities, the
coarse cutoff and the zero/one-defect subfamily are retained separately.
They are not needed by L11481's short modular proof.

The exact actual mixed witness is read from the existing transport owner's
assets/mixed_identity_input.json. No private path, scratch helper or cached
success is an input. Outputs report 5450 arithmetic shapes and 45 finite
tuples in eight shapes, 15 initial/21 upper-word comparisons for 3/m2,
9 comparisons for each rotation of 113, a 114-state/116-edge shadow,
and 525 excluded compact-set parameter families. The r=1,d=e_L family is
unbounded and is not exhausted by the finite tuple list.

Successful replay certifies those finite obligations at author scope; it
does not prove external source inputs, one-law assembly, RF, or L526.

The separate [[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/_index|L11482 evidence]] rebuilds the
exact logarithm intervals and finite congruence box used in the conditional
RF exclusion. This entry point keeps its finite-word scope; neither checker
proves the external logarithmic-form theorem.
