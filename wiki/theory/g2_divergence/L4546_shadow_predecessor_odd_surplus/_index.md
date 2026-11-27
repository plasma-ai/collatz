---
name: theory/g2_divergence/L4546_shadow_predecessor_odd_surplus
title: "Shadow-prefix descent requires an odd-count surplus"
desc: "Every cheaper predecessor meeting 8^N-5 during its initial shadow uses extra odd steps; a ternary residue guard gives a literal example beyond that boundary."
tags: []
sources: []
id: L4546
statement: |
  Let N>=3, n=8^N-5, and 0<=t<=3N. If z>0 is an ordinary
      integer with T^L(z)=T^t(n) and the L-step path from z has no
      more odd steps than the t-step path from n, then
      (u(z),d(z))>=(u(n),d(n)) in lexicographic order, where
      d(x)=v2(x+1), u(x)=(x+1)/2^d(x). There is no bound on L or z.
      The odd-surplus restriction is sharp as a method boundary: if
      d(n)=2 and 81 divides 8n+3, then a=(128n-33)/81 is a positive
      integer of smaller (u,d) order and T^8(a)=T(n), with four extra
      odd steps. For the shadow family with N odd this guard is exactly
      N=13 modulo 18. It does not cover the other eight odd classes.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:52:49Z
---

# Shadow-prefix descent requires an odd-count surplus

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4546_shadow_predecessor_odd_surplus/_proof|_proof]]: Every cheaper predecessor meeting 8^N-5 during its initial shadow uses extra odd steps; a ternary residue guard gives a literal example beyond that boundary.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review, formal verification, or whole-target solution is asserted.

The family also witnesses [[theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_index|L4540’s failure of a uniform finite-history half-source depth bound]]. The present proof derives its phase formula and uses the full original odd-part/depth price.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/_index|exact evidence]] checks the stated finite examples
and controls. Quantified conclusions rest on the argument, not on a finite search.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|paired-source argument]] explains the implication for
original-source descent and the missing coverage. L528 remains open.
