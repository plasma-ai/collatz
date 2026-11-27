---
name: theory/g2_divergence/L9333_pointwise_transport_variation
title: "Summable variation of pointwise affine transport"
desc: "A finite positive affine palette has summable logarithmic edge defects on divergent ordinary orbits; a linear output clock bounds their number by o(N^(133/143)) for unit slope ratios."
tags: []
sources: []
id: L9333
statement: |
  Let x_t=T^t(n) diverge for one positive integer n, where T(x)=(3x+1)/2
  for odd x and x/2 for even x. Let m be one positive integer and s_t a
  nondecreasing sequence of nonnegative integers. Suppose
  T^(s_t)(m)=a_t x_t+b_t, with (a_t,b_t) in one finite rational palette
  whose slopes are positive. Put k_t=s_(t+1)-s_t, e_t=x_t mod 2,
  q_t equal to the number of output odd steps in [s_t,s_(t+1)), and
  R_t=3^(q_t-e_t) 2^(1-k_t) a_t/a_(t+1).
  Then the output is divergent, s_t tends to infinity, and
  sum_t |log R_t| is finite. If all slope ratios lie in 2^Z 3^Z and
  s_t=O(t+1), then #{t<N:R_t!=1}=o(N^(133/143)). No bound on an
  individual output advance, word completeness, or input exponential
  growth is assumed. These conclusions do not assert that only finitely
  many edges have R_t!=1.
status: proved
tier: 0
depends_on: [L683, L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:57:48Z
---

# Summable variation of pointwise affine transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9333_pointwise_transport_variation/_proof|_proof]]: An exact multiplicative balance, reciprocal summability, and convexity give finite total logarithmic variation and a sublinear count of nonexact edges.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is a conditional transport
theorem, not a construction of its fixed output or palette.

**Dependency roles.** [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies the full reciprocal sum for each divergent ordinary orbit]];
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective two-logarithm bound with exponent 133/10]].
The result retains those premises at their stated standing.

Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|exact evidence]]
checks the local identity on finite ternary, signed, and quinary examples;
it does not test the divergent-orbit quantifier computationally.

## Roadmap

The theorem is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|source-paid coasting sketch]]
still needs a fixed paid output and full H2 transfer at sparse checkpoints.
