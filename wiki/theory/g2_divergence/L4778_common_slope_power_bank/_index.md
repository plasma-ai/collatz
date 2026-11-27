---
name: theory/g2_divergence/L4778_common_slope_power_bank
title: "Common-slope power banks and paid period differences"
desc: "Equal-count macros retain one denominator and opposite coefficient valuations; an exact digit filter quotients periods with its source and tail costs explicit."
tags: []
sources: []
id: L4778
statement: |
  For admissible ordinary N>=20, N=20 mod 30, v_2(N) in {1,2},
  let Y_0=7*3^N and let an accepted literal depth word from
  Z_N=(Y_0-7)/22 encode m>=1 macros, epsilon_j=1 for 23 and
  epsilon_j=0 for 32, with 0<=j<m. Put
  P_epsilon=sum_j epsilon_j*128^j*243^(m-1-j). Then
  128^m*(115*Y_end+2187)=805*3^(N+5m)+2187*3^(5m)+91080*P_epsilon,
  and the complementary identity replaces 2187 by 2979 and
  +91080*P_epsilon by -91080*P_(1-epsilon).
  At S={infinity,2,3,5,11,23,331}, either bank with k nonbaseline
  letters yields a primitive vector with H<=805*3^(N+5m) and
  normalized product 7*2^(-q)/H^(k+2), where
  q=7m+v_2(115*Y_end+c_baseline), for coordinate forms except the
  full sum replacing the source at two. All nonempty subsums are
  nonzero, and every integer relation involving the source has
  maximum absolute coefficient at least (805/3771)*3^N.
  With epsilon zero outside its range, ell>=1, d_j=epsilon_j-epsilon_(j-ell),
  Q_ell=243^ell-128^ell and W=115*Y_end+2187, the paid quotient is
  (Q_ell/115)*128^m*W=7*Q_ell*3^(N+5m)
    +(2187*Q_ell/115)*3^(5m)
    +792*sum_(j=0)^(m+ell-1) d_j*128^j*243^(m+ell-1-j).
  Its complete dyadic precision is unchanged; moving terms j>=m
  to the endpoint preserves q>=7m, without asserting the surplus.
  More generally, for distinct words u,v with the same positive
  counts of 2 and 3, put t=T(u), o=O(u), Q=3^o-2^t and
  c_u=22E_u-7Q. Then 9Q<=c_u<=81Q, c_u is odd, v_3(c_u)>=2,
  and v_2(c_u-c_v)=T(p)+3, v_3(c_u-c_v)=O(s)+2, where p,s
  are the longest common prefix and suffix. Every coefficient
  outside the stated place set remains paid.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# Common-slope power banks and paid period differences

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4778_common_slope_power_bank/_proof|_proof]]: Composition gives the macro banks; extremal prefix and suffix valuations survive grouping; a period filter refunds only a justified common factor.

***

**Standing.** Elementary author-recorded proof, tier 0. These are exact
identities, valuation statements and product calculations. They do
not assert a uniform precision estimate.

Use f_d(z)=(3^d*z+2^d)/2^(d+1), Y=22z+7, T=sum(d+1),
O=sum d and 2^T f_w(z)=3^O z+E_w. Accepted literal words have
all departures and endpoints in {z>=4:v_2(z) in {2,3}}. The two
baselines in the statement keep the same original N and code.

## Roadmap

The construction is proved at author level.
[[theory/g2_divergence/L4780_uniform_macro_price/_index|D12 states the open uniform price]]
for this point set. The
[[theory/g2_divergence/L4779_repeated_word_original_power/_index|effective repeated-word estimate]]
handles bounded period-defect complexity, while arbitrary complexity
remains open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/_index|research sketch]] keeps growing periods, all-root coverage
and H2 extraction as separate obligations.

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|literal common-slope, filter, valuation and control checks]].
