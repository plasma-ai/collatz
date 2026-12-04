---
name: theory/models_computation/source_elimination/L10005_unblocking_without_descent/evidence
desc: "One fixed positive original refutes mandatory descent and reciprocal-budget repayment."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10005_unblocking_without_descent/evidence

[[theory/models_computation/source_elimination/L10005_unblocking_without_descent/_index|..]]

[[theory/models_computation/source_elimination/L10005_unblocking_without_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10005_unblocking_without_descent/evidence/main.py

The fixed j is read from the sibling L10002 evidence asset, whose
carry_counterexample row is the exact input in the claim. The checker
recomputes 213 native letters, the crossing, every multiplier and the
residual budget. It exhausts all formal offsets -212 through 212 for all
terminal clocks through 212. No new lift or later suffix is selected.
Expected runtime is under ten seconds.

The default runs the full stated finite check. All mathematical comparisons
are exact integer or rational operations. The Checker records remain active
under `python -O`; failure exits nonzero. These are author checks, not an
independent examination or proof of any unbounded search assertion.
Dependencies are the Python standard library and the repository tools package.
No cached success output is used as evidence.
