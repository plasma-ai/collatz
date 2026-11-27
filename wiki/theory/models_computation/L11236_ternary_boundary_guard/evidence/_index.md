---
name: theory/models_computation/L11236_ternary_boundary_guard/evidence
title: "Evidence for ternary boundary separation"
desc: "Exact small jump ranks, integral cofactor certificates, eighteen full native row prices and both nonvanishing controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:26:06Z
---

# Evidence for ternary boundary separation

[[theory/models_computation/L11236_ternary_boundary_guard/_index|..]]

[[theory/models_computation/L11236_ternary_boundary_guard/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11236_ternary_boundary_guard/evidence/main.py`.
The entry point checks every eligible sign prefix through J=4 up to
complementation, including an integral cofactor row and its primitive
coefficient bound. It checks the eighteen supplied rows on nine finite
native sources selected at recurrence jumps modulo three. Every row is
shifted back to the same original before the full endpoint, denominator,
content and ordinary/complementary inverse-lift checks.

The two Pade fixtures test a bounded pair whose positive real root
exceeds 516 but whose ternary guard is useful, and the retained
ordinary positive zero whose top numerator coefficient vanishes.
The complete retained positive-zero and cycle controls are also replayed.
No changing finite source is interpreted as one infinite source.

`assets/rows.json` and `assets/pade.json` contain exact input words,
rows and sources. Weighted lattice reduction generated some of the
rows; the retained verifier checks the rows themselves and does not
assume optimality or a uniform height bound.
