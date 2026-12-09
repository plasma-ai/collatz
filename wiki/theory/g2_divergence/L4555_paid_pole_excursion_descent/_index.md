---
name: theory/g2_divergence/L4555_paid_pole_excursion_descent
title: "Paid B-phase entry into an unbounded 17/32-pole excursion language"
desc: "Paid B-phase entry into an unbounded 17/32-pole excursion language."
tags: []
sources: []
id: L4555
statement: |
  Let U=111110100000000011, Z=000111111100010000 and P(x)=(17x-15)/32.
  An ordinary positive shortcut source whose entire parity tape is in
  {1,U} with infinitely many U has the smaller positive integer source
  P(n), whose tape replaces U by Z. Alternatively start at B2(x)=(17x-75)/32
  or B3(x)=(17x-55)/32, follow any finite compatible B-phase prefix
  (input 1^d0, d in {2,3}), then one of the bridges
  B2 to P: 11011101100 maps to 01111010101;
  B3 to P: 11101101100 maps to 11101010101,
  and thereafter the same pole token language. The source is the original
  B2(n) or B3(n), with no tail restart. In every case it is integral,
  positive and smaller than n, and divergence and H2 transfer both ways.
  The pole sublanguage 1^r U, r>=12, contains formal positive-growth H2
  tapes of unbounded depth. No infinite ordinary realization is asserted.
status: proved
tier: 0
depends_on: ["L4500", "L4552", "L4553", "L4554"]
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# Paid B-phase entry into an unbounded 17/32-pole excursion language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4555_paid_pole_excursion_descent/_proof|_proof]]: Exact argument and limitations of L4555.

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

The stated paid B-phase entry into the 17/32-pole excursion language is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
