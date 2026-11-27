---
name: theory/g2_divergence/L4502_fixed_tail_dyadic_prefix_bound
title: "A fixed dyadic tail map pays only finitely many initial depths"
desc: "A fixed dyadic tail map pays only finitely many initial depths."
tags: []
sources: []
id: L4502
statement: |
  Fix h(x)=(a x+b)/2^m with a a positive odd integer, b an integer,
  m a nonnegative integer, and h(-1/2)<-1. Only finitely many integers
  D>=1 admit an output parity word V such that pulling h(T^{D+1}(n))
  back through V, using the affine input word 1^D0, gives an affine
  source rho*n+beta with 0<rho<1 which is integer on an entire nonempty
  finite parity cylinder contained in the input word 1^D0. The output
  length is unrestricted. For the tail maps (13x-15)/16, (13x-11)/16,
  (17x-75)/32 and (17x-55)/32, respectively, D is at most 3,3,4,5.
  The assertion does not impose, or cover, additional odd-modulus
  restrictions on the source cylinder.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# A fixed dyadic tail map pays only finitely many initial depths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4502_fixed_tail_dyadic_prefix_bound/_proof|_proof]]: Exact argument and scope of L4502.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI.
No independent examination or Lean warrant is claimed. The exact statement is
in the frontmatter; the [proof](_proof.md) supplies its argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|The original-source descent sketch]] explains how this
result bears on L528 and states the remaining coverage gap. This claim does
not settle L528.

## Roadmap

The stated result is complete at author standing. Its restrictions and the
next mathematical obligation are given in the argument and the linked sketch.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared executable evidence and its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py
~~~
