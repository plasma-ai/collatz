---
name: theory/models_computation/pair_trace/L6069_changing_label_forest/evidence
desc: "Exact selector, complete finite inverse forest, original-source and control checks for L6069."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:34:16Z
---

# theory/models_computation/pair_trace/L6069_changing_label_forest/evidence

[[theory/models_computation/pair_trace/L6069_changing_label_forest/_index|..]]

[[theory/models_computation/pair_trace/L6069_changing_label_forest/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6069_changing_label_forest/evidence/main.py`.
Full and quick modes have identical coverage. The driver uses Python's
standard library and the repository evidence helpers; it should take
under a minute and less than 2 GiB. All decisive arithmetic is exact.
It writes only disposable JSON under ignored `output/` and needs no
private file or saved success result.

The complete recursion is generated through k=28. Independent inverse
enumeration checks all boundary and fractional states at spine times
0,1,2,4,8,12,16,20. There are 800 explicit guarded realizations for
k<=12 and q=0,1,2,5. Original trajectories 15,27,31,47,251 check the
full source equation, level-weight cancellation and least binary
realizers of the late splices. A separate finite forest enumeration
checks distinct coordinates, positivity, label transport and rounded
Ax2 at rho=1 through spine time 20 and twelve more inverse steps.
At spine times 0,4,8 its integer-node sum is compared with an
independently recursive truncated Green sum, including cycle visits.

The control checks include the R-cycle 4,6,9, its exact conjugacy to
3x-1, and the 9/8 clock at selector target 5. Exact W_2, sibling
covariance and the L1-spike identities test the supporting
ancestry-amplification page. These are finite algebraic checks, not
certificates for asymptotic density, Ax1, Ax3 or a signed-entry bound.
The infinite selector and counting results rest on the written proof.
