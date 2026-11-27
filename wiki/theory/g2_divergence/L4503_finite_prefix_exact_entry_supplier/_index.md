---
name: theory/g2_divergence/L4503_finite_prefix_exact_entry_supplier
title: "Finite input data do not supply a smaller ancestor of the entry target"
desc: "Finite input data do not supply a smaller ancestor of the entry target."
tags: []
sources: []
id: L4503
statement: |
  For every positive integer n whose first three literal unit-gap
  return depths under shortcut Collatz T are 5,2,2, there are integers
  1<=m<n and j>=0 such that T^j(m)=(4131n-1213)/2048.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Finite input data do not supply a smaller ancestor of the entry target

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4503_finite_prefix_exact_entry_supplier/_refutation|_refutation]]: Exact argument and scope of L4503.

***

**Standing.** Author-recorded refutation, tier 0, by Plasma AI.
No independent examination or Lean warrant is claimed. The exact statement is
in the frontmatter; the [refutation](_refutation.md) supplies its argument.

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
