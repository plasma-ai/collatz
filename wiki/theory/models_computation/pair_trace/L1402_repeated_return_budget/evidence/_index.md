---
name: theory/models_computation/pair_trace/L1402_repeated_return_budget/evidence
desc: "Exact finite rational-return and mixed-cycle certificates for L1402."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:19:06Z
---

# theory/models_computation/pair_trace/L1402_repeated_return_budget/evidence

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|..]]

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1402_repeated_return_budget/evidence/main.py
~~~

The full check uses exact integers and fractions, the shared Checker, and
no external data or solvers. All witness inputs are explicit in the program
and explained in the owning proof. Expected runtime is a few seconds and
memory well below 1 GiB. It writes no files; failed obligations return
nonzero even under Python -O. No reduced mode is offered.

The finite checks support the arithmetic formulas in the proof. They do
not independently verify the all-parameter or asymptotic arguments, and
do not establish positive convergence. The owning claim remains
author-recorded, tier 0.
