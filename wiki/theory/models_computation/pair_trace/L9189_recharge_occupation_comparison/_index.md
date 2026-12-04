---
name: theory/models_computation/pair_trace/L9189_recharge_occupation_comparison
desc: "Single-branch recharges occur at every valuation switch and have the same finiteness as weighted occupation."
tags: []
sources: []
id: L9189
statement: |
  For the positive odd map S and fixed odd y, let tau be the first hitting
  time of 1, x_i=S^i(y), a_i=v2(3x_i+1), c_i=3^i/2^sum_(j<i)a_j,
  L_i=x_i/c_i and w_i=L_i^(-2). For i<tau put
  F_i=v2((3-2^a_i)x_i+1), and for i+1<tau put R_i=F_(i+1)-F_i+a_i.
  If a_(i+1)=a_i then R_i=0; otherwise F_i=a_i+min(a_i,a_(i+1))
  and R_i>0. Define B_y(N)=sum_(0<=i<N,i+1<tau)w_(i+1)R_i,
  B_y=sum_(i+1<tau)w_(i+1)R_i and
  O_y=sum_(i<tau)w_(i+1)a_i, as extended nonnegative sums.
  Then B_y<infinity iff O_y<infinity, and B_y<=(9/2)O_y.
  For N<tau, B_y(N)=sum_(i<N)w_(i+1)a_i+w_N F_N-w_0 F_0
  +sum_(i<N)(w_i-w_(i+1))F_i.
  At L6000 scope, L529 holds iff every finite original-source cohort has
  a uniformly bounded partial bank. No uniform dependence on cohort size
  is required. The source y=1 has both sums zero.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:16:18Z
---

# theory/models_computation/pair_trace/L9189_recharge_occupation_comparison

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_proof|_proof]]: Complete argument and scope for L9189.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies only finite completion for the divergent-source direction]]. The recharge and occupation comparisons are
proved directly, without that premise.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the full guards, exact identities and stated finite witnesses]].
Run its documented `main.py` from the repository root. Finite checks support
the algebraic interfaces; the proof supplies the infinite statements.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/_index|source-bank construction retains the unpaid cumulative cofactor term and the actual aggregate excursion alternative]].
No bound proving L529 is asserted.
