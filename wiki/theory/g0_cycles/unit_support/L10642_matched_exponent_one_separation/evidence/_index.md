---
name: theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence
desc: |
  Exact logarithm intervals and complete odd-index recurrence checks for all 16666 admissible matched cores below 100000.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:54:30Z
---

# theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence

[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|..]]

[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/main.py

The full run takes a few seconds in the repository Python environment and
uses only the standard library and the shared evidence helpers. There is no
reduced mode. The exact domain is g=5 modulo 6 with 5<=g<100000.

The owning proof reduces every nonbase index pair in this finite core range
to max(j,J)<10^22 using Matveev's Corollary 2.3. The driver constructs
outward logarithm intervals at scale 2^256 from 100 atanh-series terms and
integer square-root enclosures. Rational continued fractions propose
reduction integers; every accepted integer is checked against the rigorous
intervals. The resulting strict index cutoff is at most 16. Exact Pell
recurrences then give only j=J=t=R=S=1 in every case.

All required inputs are the explicit range and constants in the driver.
No cached success or numerical proposal is an acceptance condition. Failed
precision, range, distance, or recurrence obligations raise an exception,
including under Python optimization. The driver also checks the large-core
boundary inequalities and the declared finite domain count. Disposable
certificate summaries are written only under ignored output/.

The executable does not prove the all-degree divided-difference formulas,
their integer coefficients, matrix independence, or the source-forcing
implication. The first three have mathematical arguments in the owning
proof; the source implication remains open.
