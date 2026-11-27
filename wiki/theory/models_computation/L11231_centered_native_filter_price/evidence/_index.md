---
name: theory/models_computation/L11231_centered_native_filter_price/evidence
title: "Evidence for the complete centered filter price"
desc: "Exact finite endpoint, saturated-kernel, primitive-price and positive-zero checks for L11231."
tags: []
sources: []
created: 2026-10-29T06:05:16Z
updated: 2026-10-29T06:05:16Z
---

# Evidence for the complete centered filter price

[[theory/models_computation/L11231_centered_native_filter_price/_index|..]]

[[theory/models_computation/L11231_centered_native_filter_price/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11231_centered_native_filter_price/evidence/main.py`.
It checks all8190 binary words of lengths one through twelve, their42264
weighted integer kernel basis rows,300 additional inverse lifts and the
retained positive-zero examples. Expected runtime is under a minute.

The implementation and exact zero fixtures live with
[[research/models_computation/source_arithmetic_tools/logarithms/evidence/_index|the common research evidence that tests the full source construction]].
Only repository paths are used. Integer and rational checks remain active
under optimized Python; the repository supplies tools and python-flint.
The proof establishes the infinite quantifier; this finite replay confers
no independent verification tier and supplies no uniform useful-row bound.
