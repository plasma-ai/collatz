---
name: theory/g1_tower/L3881_asynchronous_source_contraction
desc: An explicit congruence family has a smaller positive source joining its future at a different clock, outside the original-source predecessor class.
tags: []
sources: []
id: L3881
statement: |
  For the shortcut Collatz map T and each integer R>=0, put
  n_R=159+2^12*3^23 R and u_R=27+2^46 R. Then
  0<u_R<n_R and T^12(n_R)=T^46(u_R)=2308+3^33 R.
  Moreover T^k(u_R) is never n_R for any integer k>=0.
  Thus u_R is a smaller source sharing a future state with n_R,
  but is not a predecessor of n_R.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:43:45Z
---

# theory/g1_tower/L3881_asynchronous_source_contraction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3881_asynchronous_source_contraction/_proof|_proof]]: An explicit congruence family has a smaller positive source joining its future at a different clock, outside the original-source predecessor class.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) has not been independently reviewed or formally verified.
No infinite positive integer H1 orbit is asserted or excluded by this claim.

**Scope and consequence.** This is a fully integral repair of the
same-clock restriction, on one explicit original-source congruence family.
It lies outside the predecessor conclusion of
[[theory/g1_tower/L3587_affine_deep_block_filters/_index|the fixed-depth
affine filter classification]], whose hypotheses are different. It does
not contradict that classification. The fixed word family does not cover
all tending-depth schedules or provide a descent below an original seed
merely by applying it to a later, larger state.

**How to verify.** Read the complete proof and the scope of the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/_index|retained exact finite controls]].
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/main.py`.
The all-parameter conclusion rests on the written argument, not on its finite
calibrations.

## Roadmap

The family and its source guard are explicit. The remaining task is a
growing legal changed-clock construction selected by the full original
integer H1 orbit, with both source height and congruence retained. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|source-descent sketch]] also gives a finite
endpoint where no smaller source works at any clock.
