---
name: theory/models_computation/burst_compression/L4462_signed_p5_group_budget
title: "Signed P5 group budget"
desc: "The signed unit-deposit shift has source dominance and a complete budget, including bounded internal group gaps."
tags: []
sources: []
id: L4462
statement: |
  For every fixed m>=1 and delta>0 there is c>0 such that every actual
  positive integer P5 window with initial z=2 modulo 3, in the odd integer
  coordinate u=(z+1)/3 and partitioned into m nonempty contiguous signed
  groups, has
  P=core_(2,3)(u_0)*product abs(E_l)/2^L >= c*H^(-delta). Here P5 means each
  complete burst has k in {2,3} and e=1, E_l are the exact local signed
  deposits, and the actual height is H=3^N*u_0. No exceptional subspace
  contains an infinite small-product family of these vectors.
status: proved
tier: 0
depends_on: [L4460, L4461]
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:50:06Z
---

# Signed P5 group budget

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4462_signed_p5_group_budget/_proof|_proof]]: The exact bank identity A+11B=1-Q excludes every zero subsum containing the source.

[[theory/models_computation/burst_compression/L4462_signed_p5_group_budget/source_costs|source_costs]]: Fixed-prefix deletion is legitimate, but adaptive deletion retains an unbounded ordinary-source price.

***

**Statement.** For every fixed m>=1 and delta>0 there is c>0 such that every actual positive integer P5 window with initial z=2 modulo 3, in the odd integer coordinate u=(z+1)/3 and partitioned into m nonempty contiguous signed groups, has P=core_(2,3)(u_0)*product abs(E_l)/2^L >= c*H^(-delta). Here P5 means each complete burst has k in {2,3} and e=1, E_l are the exact local signed deposits, and the actual height is H=3^N*u_0. No exceptional subspace contains an infinite small-product family of these vectors.

The condition on the initial z holds after one P5 burst. Applying this
coordinate to an infinite P5 tail therefore discards at most one fixed
initial burst and keeps one ordinary integer source throughout.

**Current verification record.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|L4460 excludes the exceptional subspaces]].
[[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_index|L4461 supplies the complete-burst recurrence]] used for the coordinate substitution.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

## Roadmap

The stated result has no unresolved mathematical step in the author argument; independent review remains absent.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
