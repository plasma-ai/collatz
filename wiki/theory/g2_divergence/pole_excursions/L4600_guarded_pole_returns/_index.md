---
name: theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns
title: "Guarded returns between the 17/32 pole and the two B phases"
desc: "Guarded returns between the 17/32 pole and the two B phases."
tags: []
sources: []
id: L4600
statement: |
  For the shortcut map T, put P(x)=(17x-15)/32, B2(x)=(17x-75)/32,
  and B3(x)=(17x-55)/32. The six word pairs in the argument are exact
  affine transitions, including P-to-B2 of length 22 and P-to-B3 of
  length 23. For an ordinary positive input with the stated word and
  terminal residue 31, 27 or 7 modulo 32 according to the target P,
  B2 or B3, and a positive initial output, each pair is a literal
  ordinary paired history. Together with the four displayed B-block
  edges and the common-one pole edge, their canonical coefficient
  paths contain 61 states, with positive slopes in [17/2592,1377/32]
  and nonzero absolute pole gaps in [17/96,351/8]. The P, B2 and B3
  vertices are strongly connected. No shortest-return or source-coverage
  assertion is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Guarded returns between the 17/32 pole and the two B phases

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns/_proof|_proof]]: Exact proof, controls and limitations of L4600.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/_index|exact evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~
