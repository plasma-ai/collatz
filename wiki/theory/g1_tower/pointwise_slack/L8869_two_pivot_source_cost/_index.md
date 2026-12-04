---
name: theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost
desc: |
  Exact two-pivot recovery of every original toll has a complete source price that grows linearly on a fixed-cycle counterfamily.
tags: []
sources: []
id: L8869
statement: |
  In a positive integer path 2^K_i m_(i+1)=3^D_i m_i+C_i,
  with banks and tolls prime to six and D_i,K_i>=2, put
  M=m_0, B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i and
  R_i=3^D_i-2^K_i. Choose independent pairs (R_0,C_0),(R_l,C_l),
  Delta=R_0 C_l-R_l C_0. Put A_i=R_i C_l-R_l C_i,
  Z_i=R_0 C_i-R_i C_0, W_i=2^B_i 3^(E_t-E_(i+1)),
  A=sum W_i A_i, Z=sum W_i Z_i, N=B_t, E=E_t,
  T=2^N m_t-3^E M. Then Delta C_i=C_0 A_i+C_l Z_i for every i,
  and max(|A|,|Z|,|Delta|)/gcd(A,Z,Delta)>=T/(C_0+C_l).
  With F_j(x)=R_j x+C_j the source triple
  (A F_0(M),Z F_l(M),-Delta 2^N(m_t-M)) sums to zero.
  Fix a positive cycle through M and a nonreturn phase bank b.
  Repeat the cycle r times and stop at b, using fixed independent
  pivots in that cycle, and assume F_0(M)F_l(M)F_0(b)F_l(b)!=0.
  For every fixed delta>=0, the dyadic and three-place diagnostics
  defined in L8868 for this primitive source triple both equal
  -(1+delta)N+O(1) as r tends to infinity. If each original toll
  satisfies log2 C_i<=.951K_i, the two retained outside parts have
  logarithmic product exceeding sum log2 C_i by at least
  1.049N-O(1). Constants depend on the fixed cycle and pivots.
status: proved
tier: 0
depends_on: [L8868]
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T20:02:16Z
---

# theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost/_proof|_proof]]: Exact accumulated coefficients and bounded cycle gcds retain the outside costs lost by local rank reduction.

***

**Standing.** Author-recorded elementary proof, tier 0. The cycle
family has bounded clocks. It refutes the cheap complete two-pivot
certificate rule, not the growing-clock target or a supplier with an
unspecified coefficient on the sum of logarithmic clock costs.

**How to verify.** Read the [complete source and valuation proof](_proof.md).
The [[theory/g1_tower/pointwise_slack/evidence/_index|shared evidence]]
checks the hypotheses on the retained seven-edge cycle and reconstructs
the finite source triples. The [[research/spine_potential/pointwise_slack/pivots|pivot
analysis]] includes the rank-one, return and zero-form cases.

## Roadmap

The stated obstruction concerns this fixed-basis certificate. Paying
changing forms and all joining factors from the original tolls remains open.
