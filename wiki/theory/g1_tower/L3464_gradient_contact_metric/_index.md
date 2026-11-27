---
name: theory/g1_tower/L3464_gradient_contact_metric
desc: The full evaluation kernel is a one-degree discrete gradient, giving a polynomial comparison for the metric after any finite independent block of contacts.
tags: []
sources: []
id: L3464
statement: |
  Let D>=1, L>D, and use the weighted Euclidean contact space
  K(D,L) at X=2/3, with positive fixed polynomial weights a,b.
  Suppose evaluation has rank two before and after r>=1 consecutive
  independent added contact equations. Let H be the old quotient metric, R the
  r-by-2 defects of its least lifts, and S the residual defect
  covariance on the evaluation kernel. Let T_- be the covariance
  of these r consecutive defects on K(D-1,L), using degree D-1
  weights, and let J have diagonal 1 and subdiagonal -3/2.
  With Z=J T_- J^t/9, one has Z/4<=S<=D^2 Z and
  H_new=H+R^t S^(-1)R<=H_bar=H+4R^t Z^(-1)R<=4D^2 H_new.
  The inequalities are in Loewner order. Redundant contacts require
  restriction to their common independent defect space. The result
  gives no bound relative to arithmetic precision.
status: proved
tier: 0
depends_on: [L3446, L3461, L3462]
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3464_gradient_contact_metric

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3464_gradient_contact_metric/_proof|_proof]]: Polynomial division identifies the complete kernel, and discrete-gradient energy bounds compare its dual defect covariance.

[[theory/g1_tower/L3464_gradient_contact_metric/evidence/_index|evidence/]]: Exact full-kernel factorization, covariance inequalities and complete-block metrics, with degeneracy and expensive-relaxation controls.

***

**Standing.** Author-recorded proof and exact rational checks, tier 0.

**Dependency roles.** [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 identifies the full evaluation kernel by polynomial division]].
[[theory/g1_tower/L3461_projective_source_quotient/_index|L3461 supplies the least-lift quotient metric]].
[[theory/g1_tower/L3462_quotient_contact_price/_index|L3462 supplies the orthogonal contact-correction argument]], extended here to a block.

Only one degree is lost in the kernel parametrization, regardless of
the block length. The upper metric is within a factor $2D$ in norm
of the exact new metric. This avoids a potentially exponential loss
from removing one degree per contact, but does not make the exact metric
small.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3464_gradient_contact_metric/evidence/main.py`.
The proof is in [_proof.md](_proof.md); the checks reconstruct the complete
source kernels and verify the covariance and metric inequalities exactly.

## Roadmap

The finite comparison is closed at author standing. Bounding this metric
against fresh source precision is an open input to the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal supplier sketch]].
