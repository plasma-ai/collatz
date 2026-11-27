---
name: theory/models_computation/L9490_base_six_cost_census
title: "Two-state base-six costs cannot pay every unit shortcut edge"
desc: "A complete canonical carry product and exact rational Farkas replay exclude all one- and two-state additive base-six costs; the bound is a complete finite census."
tags: []
sources: []
id: L9490
statement: "Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1. A finite additive base-six readout reads the full canonical LSB-first base-six word, accumulating nonnegative rational transition and terminal weights. No such readout with at most two reachable states satisfies h(n)>=h(T(n)) for every n>1 not divisible by 3, strictly whenever n is odd. The state bound counts states reachable from the initial state on digit words."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:09:53Z
---

# Two-state base-six costs cannot pay every unit shortcut edge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9490_base_six_cost_census/_proof|_proof]]: Canonical carry guards and shortest-path potentials reduce every fixed table to a rational system; exact duals cover every one- and two-state structure.

[[theory/models_computation/L9490_base_six_cost_census/evidence/_index|evidence/]]: Re-runnable exact integer and rational checks, with explicit finite scope and author standing.

***

**Statement.** Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1. A finite additive base-six readout reads the full canonical LSB-first base-six word, accumulating nonnegative rational transition and terminal weights. No such readout with at most two reachable states satisfies h(n)>=h(T(n)) for every n>1 not divisible by 3, strictly whenever n is odd. The state bound counts states reachable from the initial state on digit words.

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed. This excludes the stated certificate class and does not settle the Collatz conjecture.

The [full argument](_proof.md) states the reduction and its scope. The [evidence page](evidence/_index.md) gives the re-runnable checks and their limitations.

[[research/models_computation/base_six_costs/_index|The related construction explains the descent link and nonlinear replacement]].

[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491 supplies an analytic arbitrary-state obstruction]],
including the present base-six class. The finite census remains a separate
exact computational argument.

## Roadmap

The stated obstruction is closed at author standing. Independent examination is absent; construction of a paying comparison outside this class remains open.
