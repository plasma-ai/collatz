---
name: theory/models_computation/source_elimination/L10006_cumulative_center_height/evidence
desc: "Exact finite lifts, denominator growth and period grouping for a false cumulative-height charge."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10006_cumulative_center_height/evidence

[[theory/models_computation/source_elimination/L10006_cumulative_center_height/_index|..]]

[[theory/models_computation/source_elimination/L10006_cumulative_center_height/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10006_cumulative_center_height/evidence/main.py

The fixed domain is m=4,8,16,32,64,128. For each word the evidence
reconstructs the least nonnegative original lift and pins its endpoint odd,
then checks the full native prefix and every completed center in it.
It verifies the stated periodic schedule, exact denominator powers,
quadratic lower sum, linear upper bound on log A and fixed grouped target.
At m=128 it compares the exact height product with A^104. All inputs
are constructed from the displayed words; no search cache is required.
Expected runtime is under ten seconds. The proof's algebra, rather than
this finite panel, establishes the unbounded ratio.

The default runs the full stated finite check. All mathematical comparisons
are exact integer or rational operations. The Checker records remain active
under `python -O`; failure exits nonzero. These are author checks, not an
independent examination or proof of any unbounded search assertion.
Dependencies are the Python standard library and the repository tools package.
No cached success output is used as evidence.
