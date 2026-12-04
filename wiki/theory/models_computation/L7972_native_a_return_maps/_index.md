---
name: theory/models_computation/L7972_native_a_return_maps
desc: |
  L7972: Deterministic pair gaps at A returns, exact shared-base triple masks, and a conditional triple-lifetime bound.
tags: []
sources: []
id: L7972
statement: |
  Let A(x)=2x/3 on 3Z and B(x)=floor((4x+1)/3) on Z. For a
  free-base pair entering BA or BBA with even gap 2z, existence
  of a native lift is equivalent to existence of the respective
  integer endpoint z'=U(z) or V(z), where 9U(z)=8z+eta with
  eta in {-2,-1,0,1,2}, and 27V(z)=32z+delta with
  delta in {4a+3b: a,b in {-2,-1,0,1,2}}. Each map is single
  valued and strictly increasing on its domain. U has domain
  z mod9 in {0,1,2,7,8}; V excludes only residues 3,9,18,24
  mod27. Their common fixed points are 0,+/-1,+/-2.
  For triple offsets (0,2u,2v), native common-base existence has
  respectively 19 residue pairs modulo9 and 349 modulo27.
  The additive pairwise test admits respectively 19 and 367.
  At successive A boundaries the critical phase t in [1,4/3)
  selects V below 9/8 with multiplier 32/27 and U otherwise
  with multiplier 8/9. Let H(M) be the supremum of successful
  returns over integers 3<=z_0<=M and all these phases, without
  output confinement, with H(M)=0 if M<3. If T3(M) is the
  supremum of lengths of critical native relative triple paths
  confined to diameter M, then T3(M)<=3H(floor(M/2))+12,
  interpreted in the extended nonnegative reals.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:15:44Z
---

# theory/models_computation/L7972_native_a_return_maps

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7972_native_a_return_maps/_proof|_proof]]: Derive the A-return maps, certify their complete masks, and reduce confined triple lifetime to off-core pair survival.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
maps and reduces the masks to complete finite residue checks. No independent
review or formal verification is claimed.

The original lower base remains shared by all paths. Determinism of a pair's
endpoint does not make pairwise tests sufficient for a triple: V admits
18 false pairwise residue pairs, including (1,2). The
[[research/record_depth_duality/evidence/_index|exact evidence]] compares every
mask class and its multiplicity with literal native paths.

The inequality supplies a conditional reduction, not a logarithmic bound.
Its unconfined quantity H retains one original integer gap and its true
phase, but does not select the original Collatz endpoint. No equivalence
or strict-weakness claim relative to boundedness is made.

## Roadmap

[[research/record_depth_duality/annular_cycles/induced_returns|The induced-return sketch]]
poses the open source-size estimate for H and retains its distinct
wide-path coverage and FAST obligations. The exact formulas, masks and
conditional consumer stated here are closed at author standing.
