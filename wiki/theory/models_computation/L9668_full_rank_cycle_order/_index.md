---
name: theory/models_computation/L9668_full_rank_cycle_order
desc: "A rank-K order retains every rotation and the original conductor without a coprimality hypothesis."
tags: []
sources: []
id: L9668
statement: |
  Let e_0,...,e_(K-1) be positive integers, A their sum,
  D=2^A-3^K>0, s_j=sum_(i<j)e_i, and x_j=N_j/D the cyclic
  rational source satisfying 2^(e_j)x_(j+1)=3x_j+1. In the order
  R_Z=Z[T]/(T^K-2^A), with rational algebra R_Q, put
  F=sum_j 2^(s_j)T^(K-1-j) and B=sum_j 2^(s_j)x_j T^(K-1-j).
  Then (T-3)B=F, B belongs to R_Z exactly when every x_j is an
  integer, R_Z/(T-3) is Z/D, F(3)=N_0, and the determinant norm
  of T-3 is (-1)^(K+1)D. No coprimality or irreducibility assumption
  is needed. For 0<=r<K, Tr(B T^(-r))/K is coefficient_r(B).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:56:10Z
---

# theory/models_computation/L9668_full_rank_cycle_order

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9668_full_rank_cycle_order/_proof|_proof]]: A rank-K order retains every rotation and the original conductor without a coprimality hypothesis.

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
