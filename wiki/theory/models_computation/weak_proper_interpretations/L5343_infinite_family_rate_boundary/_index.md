---
name: theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary
desc: "Uniform bounded defect across an infinite family does not force a positive infimum rate."
tags: []
sources: []
id: L5343
statement: |
  The functions U_j(w)=j+|w|/j, j>=1, all have increment defect zero, but inf_j U_j(w) is uniformly proper while inf_j lim_N E U_j(U_N)/N=0. This infimum fails canonical weakness at 3->5. Separately sqrt(|w|) has sublinear concatenation defect, is proper, and has fair rate zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:15:40Z
---

# theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/evidence/_index|evidence/]]: Exact arithmetic for the proper infinite family with zero infimum slope.

***

## Scope of the counterexamples

These refute rate inferences, not the boundedness target and not a theorem excluding weak infinite-family values. The finite theorem in [[theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_index|L5341]] remains intact.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. No proof of orbit boundedness or refutation of it is claimed.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
