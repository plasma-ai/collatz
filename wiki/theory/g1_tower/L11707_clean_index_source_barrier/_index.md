---
name: theory/g1_tower/L11707_clean_index_source_barrier
desc: |
  Pure two-prime source-image index and exact ternary slope do not force useful primitive gain.
tags: []
sources: []
id: L11707
statement: |
  Fix a positive ordinary integer u. For integers e,v,s>=1 and beta
  not divisible by3, let L consist of (A,B)=(3^v a,B) in Z^2 such that
  B+3^v a u=0 modulo2^e and B-beta a=0 modulo3^s. This is a full-rank
  lattice of determinant2^e 3^(v+s). If3 does not divide a, division
  by the whole gcd g=gcd(A,B) gives3|A/g and3 not dividing B/g.
  For every nonzero source value Au+B, the primitive paid gain obeys
  e-v2(g)-log2 max(|A/g|,|B/g|)<=log2(u+1). Thus fixing u=7 before
  varying e,v,s,beta gives an all-order counterexample to deriving
  unbounded guarded gain from pure two-prime index and exact ternary
  slope alone. This claim imposes no native carry-one realization.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11707_clean_index_source_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11707_clean_index_source_barrier/_proof|_proof]]: Author proof of L11707 with its full arithmetic scope and controls.

***

**Standing.** Proved at author standing, tier0. The [proof](_proof.md)
uses CRT and the ordinary integer size inequality, with the whole
content paid. It does not refute a native coefficient construction.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase|native phase comparison]] keeps the actual parameters
(e,v,s,beta)=(945,142,8,4117) of a fully reconstructed native source
image, then changes only its binary phase to source7. Its complete
endpoint test is [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/_index|re-runnable]]. The comparison rows are explicitly
nonnative and fail clearance. No H1 counterexample or independent
verification is claimed.

## Roadmap

The stated clean-index obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a native binary-phase bound beyond index and slope data in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase|the native phase comparison]] remains open.
