---
name: theory/g1_tower/L10447_sparse_source_head_obstruction
title: A same-support rational source obstructs short head constraints
desc: Positive subexponential coefficients with exactly the unit tape's support and binary orders can still force exponential cost for a nonzero head.
id: L10447
statement: |
  Write t_i=popcount(i) mod 2, d_i=4+i+t_i, S_0=0 and
  S_i=sum_{j=1}^i d_j. There are positive odd integers u_i with
  1<=u_i<2^(d_{i+1}+2) such that F_*(z)=sum 2^i u_i z^S_i
  satisfies F_*(2/3)=-81 in Q_2, while its real value is finite
  and positive. Its support and coefficient binary orders equal those
  of sum 2^i z^S_i, and log2(c_k)=O(sqrt(k)) on the support.
  For all sufficiently large n, put J=floor(n/10), m=floor(4n/5).
  Every integer polynomial Q=q_0+sum_{j=J}^n q_j z^j with q_0!=0
  and [z^k]QF_*=0 for n<k<=n+m satisfies
  ||Q||_infinity>(3/2)^J/6.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:12:00Z
updated: 2026-10-28T18:17:03Z
---

# A same-support rational source obstructs short head constraints

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10447_sparse_source_head_obstruction/_proof|_proof]]: A recursive odd remainder fixes the dyadic value, and real positivity forces exponential head height.

***

The [[theory/g1_tower/L10447_sparse_source_head_obstruction/_proof|construction and lower bound]]
are explicit. The source equation has the ordinary integer solution $M=1$,
but these coefficients are **not** the complete weights of a Collatz word:
$u_0=47$ already violates its initial even-block shape. No infinite
positive Collatz realization or counterexample to L527 is claimed.

The result rules out a head-constrained subexponential kernel bound based
only on sparse support, subexponential coefficient height and the binary
orders. It does not refute that bound for the literal coefficients $2^i$.
It also supplies a control for the
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|weighted price theorem]]:
the profile holds with $\beta=0$, but asymptotically cheap vectors cannot
escape the known integer root.

Standing is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|finite evidence]]
checks the exact remainder identity and retained kernel equations.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|source-kernel sketch]]
uses arithmetic escape in place of a compulsory nonzero head.

## Roadmap

The obstruction is proved at its stated abstraction. Using the disjoint,
consecutive binary weights of a literal word to bound arithmetic escape
remains open.
