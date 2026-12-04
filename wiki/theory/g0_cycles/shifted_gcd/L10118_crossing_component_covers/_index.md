---
name: theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers
title: "L10118: Complete crossing consumers and a weighted finite component"
desc: "Complete crossing consumers and a weighted finite component."
tags: []
sources: []
id: "L10118"
statement: "In the ordinary (3,5) cell, with S(l,a)=(u,8^l*u-a), n=14U-5 and exact permitted exponents e=1 modulo three, two infinite permitted positive ordinary paths eventually coalesce at equal clock from each of the thirteen states (1,15),(0,-10),(0,-150),(2,-1305),(0,-55),(0,-75),(0,-25),(0,-460),(3,700),(3,3130),(2,-25),(0,-70),(0,-15). Let D={(3,2160),(4,14760),(5,18880),(5,29020),(5,32380),(6,115130),(6,172695),(10,383499900),(6,501975),(5,94120)} and E={(6,186600),(8,23412060)}. Every pair of infinite permitted positive ordinary paths from D eventually coalesces or reaches H union E, where H is the fourteen-state set of L10115. The complete D covers contain 1111 leaves and 33 edges to D union H union E, each strictly decreasing J(l,a,u)=u/((a+5/21)/8^l-5/168). All denominator weights are positive on those states. No exclusion of H,E or arbitrary boundary returns is asserted."
status: "proved"
tier: 0
depends_on: ["L2758", "L2766", "L10112", "L10115"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# L10118: Complete crossing consumers and a weighted finite component

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/_proof|_proof]]: Physical cylinder replay, guarded ordinary loops and finite integer rank.

[[theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/evidence/_index|evidence/]]: Complete replay of ordinary consumers and finite component ranks.

***

The [proof](_proof.md) gives the complete cylinder certificates,
ordinary descent on two guarded control loops and a positive rational
weight on a finite component. The evidence retains 1673 covering leaves,
including an alternative whole-return treatment of S(0,-25).

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|L2758 supplies terminal coalescence and odd-zero consumers]].
[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies the 59 held bases and their valid sibling lifts]].
[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|L10112 supplies residual consumers]].
[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|L10115 supplies the rational-control consumers and defines H]].
Each exit is checked against these bases or a preceding complete cover.

**Standing.** Author-recorded, tier 0. Direct physical-cylinder replay is
author evidence, not an independent examination. The finite weighted rank
does not imply universal excursion descent; the counterexample to
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|the universal boundary rank statement]]
returns to the same B1 state with larger u.

**How to verify.** Follow the full command and declared coverage in the
[local evidence instructions](evidence/_index.md).

## Roadmap

The stated finite covers and component reduction are complete. The two
external states and other boundary families remain open. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|boundary-return sketch]]
records the surviving implications and precise remaining gap.
