---
name: theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape
desc: "The original inverse-square finite-cut escape statistic characterizes boundedness without imposing a polynomial excursion rate."
tags: []
sources: []
id: L7849
statement: |
  For any map F from positive integers to positive integers, let e_N(y)
  indicate that y<=N exits [1,N] before a repeated state, and let
  M_F(y)=sup_t F^t(y). Then C_N=sum_(y<=N)y^(-2)e_N(y)+sum_(y>N)y^(-2)
  equals sum_y y^(-2)1_(M_F(y)>N), is nonincreasing, and converges to
  sum_(M_F(y)=infinity)y^(-2). Thus C_N tends to zero iff all orbits are
  bounded. This qualitative finite-cut criterion entails no polynomial
  bound on orbit maxima for general maps: with a_k=2k+1, b_k=2^(2^k),
  F(a_k)=b_k, F(b_k)=1 and F(n)=1 otherwise, every orbit reaches 1
  while M_F(a_k)=b_k. No Collatz-specific upper estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:04:13Z
---

# theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape/_proof|_proof]]: Complete argument and precise scope for L7849.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.



## Verification

Read the proof with its explicit scope. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/_index|return evidence provides the exact finite witnesses and reproduction command]].
Finite runs do not prove a universal decay estimate.

## Roadmap

The stated intermediate result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/_index|return-flow sketch retains the fixed-source arithmetic gap]].
L529 remains open.
