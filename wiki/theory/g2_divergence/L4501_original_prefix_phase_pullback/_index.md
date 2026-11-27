---
name: theory/g2_divergence/L4501_original_prefix_phase_pullback
title: "Original-source prefix repairs into a transformed tail"
desc: "Original-source prefix repairs into a transformed tail."
tags: []
sources: []
id: L4501
statement: |
  For positive shortcut Collatz T, suppose the orbit of n starts with
  one or more specified unit-gap returns and then an infinite unit-gap
  depth-{2,3} tail. Let B at any tail return of depth e be
  (17x-75)/32 if e=2 and (17x-55)/32 if e=3. Each following row gives
  an integer m with 0<m<n whose literal orbit reaches B at the indicated
  tail entry and hence is divergent H2: initial depth 4, either next
  depth, m=(51n-93)/64; initial depth 5, next depth 3,
  m=(459n-277)/512; initial depth 5, next depth 2, n=601 mod 729,
  m=(544n-1081)/729; initial depth 6, next depth 3, n=19 mod 81,
  m=(68n-77)/81; initial depths 6,2, next depth 3,
  m=(459n-373)/512. The last row joins the transformed tail after
  both specified initial returns; the other rows join after the first.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Original-source prefix repairs into a transformed tail

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4501_original_prefix_phase_pullback/_proof|_proof]]: Exact argument and scope of L4501.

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
