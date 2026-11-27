---
name: theory/g2_divergence/L11819_synchronous_half_affine_nonjoining
title: "Cofinal synchronous half-affine tracking excludes joining"
desc: "A divergent ordinary input and one fixed output cannot share a future if their same-clock values satisfy a nonzero half-affine offset cofinally."
tags: []
sources: []
id: L11819
statement: "Let T be the positive shortcut Collatz map, n,m positive integers, and c a fixed nonzero integer. Suppose T^t(n) tends to infinity and T^t(m)=(T^t(n)-c)/2 at an unbounded set of nonnegative clocks t. Then no nonnegative a,b satisfy T^a(n)=T^b(m)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:16:59Z
---

# Cofinal synchronous half-affine tracking excludes joining

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11819_synchronous_half_affine_nonjoining/_proof|_proof]]: A divergent ordinary input and one fixed output cannot share a future if their same-clock values satisfy a nonzero half-affine offset cofinally.

***

**Statement.** Let T be the positive shortcut Collatz map, n,m positive integers, and c a fixed nonzero integer. Suppose T^t(n) tends to infinity and T^t(m)=(T^t(n)-c)/2 at an unbounded set of nonnegative clocks t. Then no nonnegative a,b satisfy T^a(n)=T^b(m).

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
supplies the stated scope. No independent review or formal verification
is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/_index|The affine-return sketch]]
distinguishes complete conditional outputs from the missing unchanged-source
acquisition theorem. This claim does not construct an ordinary divergent source.

## Roadmap

The stated proposition is proved at author standing. The linked research
retains the separate common-future, output-envelope and arbitrary-H2 obligations.
