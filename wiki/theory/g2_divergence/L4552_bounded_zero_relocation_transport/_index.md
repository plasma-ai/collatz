---
name: theory/g2_divergence/L4552_bounded_zero_relocation_transport
title: "Divergence and H2 transport under bounded ordered zero relocation"
desc: "Divergence and H2 transport under bounded ordered zero relocation."
tags: []
sources: []
id: L4552
statement: |
  Let x_t,y_t be positive integer shortcut Collatz orbits. Enumerate the
  zero positions of their parity tapes in increasing order as a_j,b_j,
  j>=0. If |a_j-b_j|<=C for one nonnegative integer C and every j, then
  d_y(t)<=d_x(t+C)+2C and D_y(t)<=D_x(t+C)+6C, and the reverse
  inequalities hold, where d_t=v2(x_t+1) and D_t=max_(s>=0)(3d_(t+s)-2s).
  The two orbits are simultaneously H2 and simultaneously divergent.
  The conclusions also hold if such a matching exists after finite
  prefixes with one fixed offset in the zero ordinals.
status: proved
tier: 0
depends_on: ["L4506", "L4550"]
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# Divergence and H2 transport under bounded ordered zero relocation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4552_bounded_zero_relocation_transport/_proof|_proof]]: Exact argument and limitations of L4552.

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

The stated bounded zero-relocation divergence and H2 transport theorem is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
