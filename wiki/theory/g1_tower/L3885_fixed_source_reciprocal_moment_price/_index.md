---
name: theory/g1_tower/L3885_fixed_source_reciprocal_moment_price
desc: Primitive reciprocal moment cancellation has a fixed-earliest source price, and exact full clearing separates a high-source-precision numerator branch.
tags: []
sources: []
id: L3885
statement: |
  Let M be a positive odd integer, N_0=0<N_1<... integers, and
  Q_0=0<Q_1<... in Z[1/3], with v2(Q_j-Q_i)=N_i for i<j and
  v2(M+Q_i)=N_i. On any finite initial pole set, let integral residues
  c have c_0 nonzero and sum_i c_i Q_i^j=0 for 0<=j<r, 1<=r<=k. Then
  v2(c_0)>=sum_(j=1..r-1)N_j. If c has exactly r sign changes after
  zero entries are removed, |sum c_i/(M+Q_i)| is at least
  2^(r(r-1)/2) rho^r/M, where rho=Q_1/(M+Q_1). This is bounded
  away from zero uniformly over r at one fixed M and earliest pole.
  More generally, write the reciprocal numerator as kappa G, with G
  primitive integral and G(0)G(M) nonzero. Its least integral-residue
  multiplier is the full-prime LCM specified in the proof. If
  v2(G(M))<N_k, its image has absolute value at least
  2^A rho^k/(M out_2(G(0))), A=sum_(i<k)N_i and
  out_2(t)=|t|/2^v2(t). No bound on the high-source-precision branch
  v2(G(M))>=N_k is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:45:38Z
---

# theory/g1_tower/L3885_fixed_source_reciprocal_moment_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_proof|_proof]]: Primitive reciprocal moment cancellation has a fixed-earliest source price, and exact full clearing separates a high-source-precision numerator branch.

[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order|maximal_order]]: Exact maximal moment weights, their reduced denominator, and complete-word source controls.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. No
whole-target conclusion or strictly weaker keystone is asserted.

**Significance.** This decides a stated construction step in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source reciprocal proof sketch]],
while retaining its ordinary-source and cofinal gaps.

**How to verify.** Read the complete proof and its scope qualifications.
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/_index|exact finite controls]]
exercise the algebra and named witnesses; infinite statements rest on
the written argument, not on finite testing.

## Roadmap

The interpolation and clearing inequalities are proved at author standing. A source-dependent numerator with useful precision, full residue price and actual-root exclusion remains open.
