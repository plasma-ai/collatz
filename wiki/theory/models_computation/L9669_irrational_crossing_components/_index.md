---
name: theory/models_computation/L9669_irrational_crossing_components
desc: "Small conjugate components exist but are irrational on positive rational sources with irrational growth root."
tags: []
sources: []
id: L9669
statement: |
  For a positive rational cyclic 3x+1 source with positive
  exponents e_j, K entries, weight A and D=2^A-3^K>0, suppose
  rho=2^(A/K) is irrational. Put s_j=sum_(i<j)e_i,
  t_j=2^(s_j)rho^(-j), W=sum_j t_j,
  b_j=t_j x_j, bbar=W/[K(rho-3)], d_j=b_j-bbar and eta_j=d_j/t_j.
  Every eta_j is irrational, sum_j d_j=0, and some cyclic edge has
  d_j<0<d_(j+1). At every such edge,
  -1/3<eta_j<0<eta_(j+1)<2^(-e_j)<=1/2.
  In particular none of these components is an integer combination of the
  rational source coordinates. The irrationality hypothesis holds whenever
  all rotations exceed one.
status: proved
tier: 0
depends_on: [L9668]
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:56:10Z
---

# theory/models_computation/L9669_irrational_crossing_components

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9669_irrational_crossing_components/_proof|_proof]]: Small conjugate components exist but are irrational on positive rational sources with irrational growth root.

***

The [proof](_proof.md) gives the argument and its precise scope.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/_index|finite replay]]
checks exact source identities, counterexamples and native controls.
No independent review, Lean proof or exclusion of ordinary cycles is claimed.

## Roadmap

The stated result has no remaining mathematical obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/_index|source-selection argument]] explains why the universal
ordinary-source residual supplier remains open.

**Dependency role.** [[theory/models_computation/L9668_full_rank_cycle_order/_index|L9668]] supplies the full-rank order and its source identity.
