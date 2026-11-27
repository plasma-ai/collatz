---
name: theory/g1_tower/L3832_sparse_source_rephasing
desc: Exact low-phase source expansions have sublinear fixed-bank arithmetic price but a linear residual prime-valuation charge.
tags: []
sources: []
id: L3832
statement: |
  Fix q in {3,5}. For A>=2 put M_A=floor(sqrt(A)). Greedily
  subtract the largest 2^r*q^b, r>=0 and 0<=b<=M_A, from the
  remainder of q^A until it is zero. This gives an exact positive
  expansion q^A=sum_(t=1..v_A)2^r_t*q^b_t with v_A=o(A).
  In any positive integer identity L=q^A*B+sum_i X_i, replacing
  the source by these copies of the same B changes
  Phi=log2(H)-log2(product out_q(x/g)) by exactly
  log2(g/g')-(v_A-1)log2(out_q(B)/out_q(g)). Here x is the
  nonzero zero-relation vector, g its full gcd, H its primitive
  maximum, g' the new gcd, and out_q removes factors 2 and q.
  The new relation is nondegenerate, g' divides g, and
  out_q(g')=out_q(g). Its source-copy cancellation charge is
  v_q(sum copies)-min_t v_q(copy_t)=A-min_t b_t>=A-M_A.
  Thus for one fixed B the arithmetic loss is o(A), whereas this
  residual cancellation charge is not O(v_A).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:51:15Z
---

# theory/g1_tower/L3832_sparse_source_rephasing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3832_sparse_source_rephasing/_proof|_proof]]: Finite irrational rotations bound the greedy copy count, and exact common-divisor bookkeeping gives both transport prices.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses only
integer arithmetic and an elementary finite rotation argument. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/_index|finite evidence]]
retains the parameters and deterministic construction, checks each
source copy and every factor in the price, and tests both source charts.
All logarithms in the statement are base two; absolute values are used
in the outside product of the zero relation.

The source coefficient B is fixed throughout each representation and
throughout the asserted asymptotic price. The assigned phases b_t are
at most sqrt(A); the copies retain their dyadic starts and copy indices.
Their full coefficient supports can overlap. This is not a compatible
packing of one-runs in the original bank.

The exact linear cancellation charge prevents using the small copy
count as a free bound on grouped residual valuation. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface|grouping interface]]
keeps this distinction explicit.

## Roadmap

The expansion and both stated prices are proved at author standing.
An H1 exclusion still requires an upper estimate retaining the full
residual charge, the outside common divisor, and the surviving clock.
