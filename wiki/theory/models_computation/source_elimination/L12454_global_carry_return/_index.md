---
name: theory/models_computation/source_elimination/L12454_global_carry_return
title: "An unbounded carry comparison at exponent returns"
desc: "An explicit potential works above any positive exponent floor; repeated lowest-level returns complete a positive ordinary source if its donor converges."
tags: []
sources: []
id: L12454
statement: >-
  Let X_t,Y_t be positive ordinary shortcut 3x+1 orbits with Y_t=3^(d_t)X_t-C_t, integer d_0,C_t, and d_t=d_0+o_Y(t)-o_X(t), where o_Y,o_X are their actual prefix odd counts and physical labels are fixed. For integers D>=1 and d>=D define K_D(d,C)=[3^(D-d)(C-1)+2^(D-d)]/(3^D-1). Every native edge with old and new exponent at least D satisfies K_D(d_next,C_next)>=(3^b K_D(d,C)+b)/2, where b is the parity of X. Consequently, if d_0=D, d_t>=D for all t and d_t=D at arbitrarily large times, then convergence of X_0 to 1 implies convergence of Y_0 to 1. The same implication holds after a finite initial segment with these properties. No bound on the intervening carry or exponent is required. No recurrence predicate is asserted for every ordinary pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# An unbounded carry comparison at exponent returns

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12454_global_carry_return/_proof|_proof]]: An explicit potential works above any positive exponent floor; repeated lowest-level returns complete a positive ordinary source if its donor converges.

[[theory/models_computation/source_elimination/L12454_global_carry_return/evidence/_index|evidence/]]: Checks 19340 exact potential edges, 6916 ballot word pairs, 21 fully priced ordinary escape members and their complete carry cycle, one exact 1600-letter packet prefix, and all four control cycles. Infinite scope follows from the four displayed slacks and the ordinary return proof.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The prescribed-source selector and the full
Collatz conjecture remain open.

**Dependency roles.** The transition inequalities and return consumer are derived directly. The packet application uses L12433 only as a separately labeled illustration of full original clocks.

## Roadmap

The stated proposition has no open proof obligation. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|carry and clock selection argument]]
places it in the complete merger sketch and states the ordinary input
still missing from that sketch.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12454_global_carry_return/evidence/main.py
```

Checks 19340 exact potential edges, 6916 ballot word pairs, 21 fully priced ordinary escape members and their complete carry cycle, one exact 1600-letter packet prefix, and all four control cycles. Infinite scope follows from the four displayed slacks and the ordinary return proof. A successful run confers no independent verification tier.
