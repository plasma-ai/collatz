---
name: theory/g2_divergence/L4553_finite_affine_h2_transport
title: "Finite positive affine companions preserve the H2 horn"
desc: "Finite positive affine companions preserve the H2 horn."
tags: []
sources: []
id: L4553
statement: |
  Let x,y be ordinary positive shortcut Collatz orbits. Suppose that
  after a finite prefix y_t=a_(s_t)x_t+b_(s_t) uses a finite list of
  affine functions with a_s>0 and that every traversed transition is an
  affine identity intertwining the actual input and output branches.
  Then x is H2 if and only if y is H2, and x is divergent if and only
  if y is divergent. In particular a finite rational synchronous
  companion of one divergent positive integer orbit has this property
  when its recurrent rational functions are nonconstant and its output
  is an ordinary positive integer orbit. No smaller source is supplied.
status: proved
tier: 0
depends_on: ["L4506", "L927"]
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# Finite positive affine companions preserve the H2 horn

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4553_finite_affine_h2_transport/_proof|_proof]]: Exact argument and limitations of L4553.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is claimed. The exact statement is in the
frontmatter and the [proof](_proof.md) supplies the argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|The excursion and transfer sketch]] states how this result
acts on L528 and the exact remaining source-coverage gap. It does not prove L528.

## How to verify

Read the proof and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/_index|shared evidence scope]]. From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/main.py
~~~

The executable checks finite identities and literal finite histories. The
written argument carries the infinite conditional conclusion.

## Roadmap

The stated finite positive affine H2-horn transport theorem is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
