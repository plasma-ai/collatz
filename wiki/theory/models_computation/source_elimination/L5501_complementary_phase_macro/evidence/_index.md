---
name: theory/models_computation/source_elimination/L5501_complementary_phase_macro/evidence
desc: "Exact original lifts, symbolic rank inequalities, terminal words, complete even exits, unpaid complements and control cycles."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:13:39Z
---

# theory/models_computation/source_elimination/L5501_complementary_phase_macro/evidence

[[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_index|..]]

[[theory/models_computation/source_elimination/L5501_complementary_phase_macro/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5501_complementary_phase_macro/evidence/main.py

The [entry point](main.py) uses exact integer and rational arithmetic.
It checks99 original terminal lifts, including odd-run lengths64,128
and256; the finite symbolic certificate proving no prefix rank payment
on the entire original guard; the universal comparison constants; the
complete even-exit formulas; and actual unpaid complement lifts with
an ineligible immediate reset. Another57 originals check the variable-clock
repair with H from42 to192, its exact original congruence, eligibility
and absence of earlier source rank payment. It checks signed boundaries and all four
complete native control cycles. It takes a few seconds or less, reads
no external inputs, and works with optimized Python.

The written valuation and cylinder arguments extend these finite
checks to the displayed unbounded families. No global exhaustion or
independent verification tier is supplied.
