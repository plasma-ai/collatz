---
name: theory/g1_tower/L10445_signed_block_debt
title: Ternary debt of a carry with boundedly many even blocks
desc: Distinct binary phases make the signed block expansion nondegenerate and give a qualitative ternary-debt bound from Evertse's theorem.
id: L10445
statement: |
  Let w be a finite binary word starting and ending in zero, let L be
  its number of maximal zero blocks, and put
  S=Car(w)=sum_{j:w_j=0} 2^j 3^{sum_{k>j}w_k}.
  For every delta>0 there is a finite nonnegative F_delta(L), depending
  only on delta and L, such that
  v3(S)<=delta log_3(S)+F_delta(L).
  Consequently, for a sequence of collections of such complete words
  whose total length is at most K, whose number is o(K), and whose
  zero-block counts are uniformly bounded, the sum of v3(S) is o(K).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:08:00Z
updated: 2026-10-28T18:17:03Z
---

# Ternary debt of a carry with boundedly many even blocks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10445_signed_block_debt/_proof|_proof]]: A unique least binary phase in every subsum removes the exceptional branch of the S-unit application.

***

The [[theory/g1_tower/L10445_signed_block_debt/_proof|proof]] applies
Theorem 2 of [[../library/evertse_1984_sums_of_s_units/_index|Evertse's published S-unit theorem]]
to the signed expansion of the complete zero blocks. It uses the theorem
at its qualitative strength; no effective constant or bound in $L$ is asserted.

The consequence applies to the full carries in
[[theory/g1_tower/L10441_complete_block_ancestry/_index|L10441]], including
internal selected odd runs after merging. L10441 is an application interface,
not a premise of the word theorem. Bounded zero-block count is an additional
hypothesis; it is not a consequence of tending checkpoint depths.

Standing is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|exact evidence]]
checks the signed expansion and the local cancellation exceptions. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|source-charge sketch]]
still needs the unrestricted debt bound and a separate payment on its
zero-debt face. This result does not imply L527.

## Roadmap

The bounded-block implication is proved. For unbounded $L_j$, the missing
input is a useful bound on $\sum_j F_\delta(L_j)$; no such input is supplied.
