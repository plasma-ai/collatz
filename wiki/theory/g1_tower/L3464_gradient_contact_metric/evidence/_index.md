---
name: theory/g1_tower/L3464_gradient_contact_metric/evidence
desc: Exact full-kernel factorization, covariance inequalities and complete-block metrics, with degeneracy and expensive-relaxation controls.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3464_gradient_contact_metric/evidence

[[theory/g1_tower/L3464_gradient_contact_metric/_index|..]]

[[theory/g1_tower/L3464_gradient_contact_metric/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3464_gradient_contact_metric/evidence/main.py`.
Allow a few minutes. The program uses exact rational Gram matrices,
Schur complements and positive-semidefinite elimination. Floating
logarithms are descriptive only; all bounds use exact arithmetic.
No saved output is consumed and checks remain active under `python -O`.

Both binary and burst sources are checked at $(D,L,r)$ equal to
$(40,65,4),(60,105,4),(80,145,5),(96,172,6)$. The retained original
bank is also used at degree 80 with $(L,r)$ equal to
$(86,20),(106,12),(145,8),(86,67)$. The program reconstructs the
full source kernel, factors every evaluation-zero direction, computes
the residual covariance independently in the gradient Gram matrix,
and checks both Loewner bounds and the final quotient-metric comparison.

Auxiliary checks retain zero lower-degree defect energy at binary
$(37,74)$ and the cycle $(2,3)$, the expensive contact at binary
$(60,113)$, and the loose degree-slack block relaxation at burst
$(80,145,5)$. The original-bank input and exact shared arithmetic
are identified in the
[[theory/g1_tower/L3463_complete_reset_transport/evidence/_index|transport evidence]].
These finite checks support the implementation; the general argument
is the written proof and remains at author standing.
