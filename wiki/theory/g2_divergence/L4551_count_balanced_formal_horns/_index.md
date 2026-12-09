---
name: theory/g2_divergence/L4551_count_balanced_formal_horns
title: "Count-balanced positive-growth formal tapes with different horns"
desc: "Count-balanced positive-growth formal tapes with different horns."
tags: []
sources: []
id: L4551
statement: |
  There are binary tapes X,Y with infinitely many zeros such that
  O_X(t)-O_Y(t) belongs to {-1,0} at every prefix and both multipliers
  3^O_t/2^t tend to infinity. For depth equal to the remaining one-run
  length and D(t)=max_(s>=0)(3d(t+s)-2s), both envelopes are finite.
  X has cofinally many pd times of depth zero, whereas D_Y(t) tends to
  infinity. Thus bounded odd-count discrepancy and positive real branch
  growth alone do not transfer formal H2. No infinite ordinary positive
  integer realization of either tape is asserted.
status: proved
tier: 0
depends_on: ["L4550"]
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# Count-balanced positive-growth formal tapes with different horns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4551_count_balanced_formal_horns/_proof|_proof]]: Exact argument and limitations of L4551.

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

The stated count-balanced formal horn construction is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
