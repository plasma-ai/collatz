---
name: theory/models_computation/L9670_shifted_norm_defect_detector
desc: "A finite family of shifted norms detects an assumed denominator defect at every prime greater than K."
tags: []
sources: []
id: L9670
statement: |
  For a positive exponent word of length K and weight A with
  D=2^A-3^K>0, let s_j be the sum of its first j exponents,
  F(T)=sum_j 2^(s_j)T^(K-1-j), N=F(3),
  and Q(t)=Res_T(T^K-2^A,F(T)+t(T-3)). If a prime p>K and e>=1
  satisfy p^e divides D but p^e does not divide N, then some integer
  t in {0,...,K-1} satisfies p^e does not divide Q(t), hence D does
  not divide Q(t). If the cyclic rational source is integral,
  then D divides Q(t) for every integer t. The hypothesis of a denominator
  defect is not inferred from positivity or closure.
status: proved
tier: 0
depends_on: [L9668]
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:56:10Z
---

# theory/models_computation/L9670_shifted_norm_defect_detector

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9670_shifted_norm_defect_detector/_proof|_proof]]: A finite family of shifted norms detects an assumed denominator defect at every prime greater than K.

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
