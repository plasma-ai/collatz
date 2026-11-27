---
name: theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/evidence
title: "Evidence for ordinary extraction from negative exponents"
desc: "Exact extraction and a complete source/donor witness, with finite boundary tests and control-cycle replay."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:44:27Z
---

# Evidence for ordinary extraction from negative exponents

[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_index|..]]

[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/evidence/main.py|main.py]]: ...

***

The command on the claim card runs `main.py` in less than one second.
It uses Python integers and fractions and the shared Checker, with exact
inputs m=42, A=3 and the original R retained in the proof and code.
It constructs the rational word from its actual parities and compares
the shifted numerators, but the final merger is checked directly on the
two ordinary integers and their literal clocks 80 and 3.

The remaining checks cover the prelude bounds for 1<=m<=512, the finite
failure to match the source 719 charge there, the first zero entrance at
m=1, and the four complete control cycles. A clock cap is a failure, not
an approximate result. Finite diagnostics are not a representation,
convergence or coverage theorem. The conditional result is proved on the
proof page; no independent verification is claimed.
