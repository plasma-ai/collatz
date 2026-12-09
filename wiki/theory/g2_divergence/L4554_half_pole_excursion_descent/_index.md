---
name: theory/g2_divergence/L4554_half_pole_excursion_descent
title: "An original half-source descent with unbounded excursions"
desc: "An original half-source descent with unbounded excursions."
tags: []
sources: []
id: L4554
statement: |
  Let W=101000000011 and V=000111010000. Suppose an ordinary positive
  shortcut orbit from n>1 has its entire parity tape concatenated from
  the tokens 1 and W, with infinitely many W tokens. Then m=(n-1)/2
  is an ordinary integer with 0<m<n, and its entire parity tape is the
  corresponding concatenation of 1 and V. The two orbits are simultaneously
  divergent and simultaneously H2. The formal input sublanguage with
  blocks 1^r W, r>=12, includes H2 positive-growth tapes of unbounded
  depth, and every input prefix multiplier in those blocks is at least one.
  No ordinary integer realization of those formal infinite tapes is asserted.
status: proved
tier: 0
depends_on: ["L4552"]
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# An original half-source descent with unbounded excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4554_half_pole_excursion_descent/_proof|_proof]]: Exact argument and limitations of L4554.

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

The stated half-pole unbounded-excursion descent is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
