---
name: theory/g2_divergence/L4504_minimal_slope_adaptive_filter_barrier
title: "Stabilization of minimal-slope moving filters"
desc: "Stabilization of minimal-slope moving filters."
tags: []
sources: []
id: L4504
statement: |
  Put r=243/128. Let positive ordinary integer endpoints x_t satisfy
  128x_{t+1}=243x_t+251+36epsilon_t with epsilon_t in {0,1}.
  For each D>=1 let gamma_D be any integer polynomial of degree at
  most D with gamma_D(1)=0, gamma_D(r)=115/128^D and coefficients
  of absolute value at most 270. Suppose one positive shortcut orbit
  has endpoints y_t=T^{7t}(y_0), with exactly five odd steps in every
  seven-step block, and y_t=gamma_{D(t)}(S)x_t-E_t for all t,
  where |E_t|<=K(D(t)+1) for a fixed K and D(t)=o(r^t).
  Then D(t) is eventually constant. If epsilon has arbitrarily long
  consecutive zero runs, no such representation exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Stabilization of minimal-slope moving filters

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4504_minimal_slope_adaptive_filter_barrier/_proof|_proof]]: Exact argument and scope of L4504.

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
