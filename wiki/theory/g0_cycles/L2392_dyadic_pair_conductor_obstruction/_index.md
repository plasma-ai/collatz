---
name: theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction
desc: "A rational period-15 witness blocks every bounded dyadic two-phase seed descent, even with arbitrary transients."
tags: []
sources: []
id: L2392
statement: |
  Start from the positive rational 3x+1 cycle with exponent word
        (1^12,2,3,7), q0=2428309 and maximum M0=2188171493/q0. Form any
        seed oddpart(abs(2^u*x_i-2^v*x_j)), i!=j, u,v integers, between
        zero and the current cycle maximum. Allow any literal transient to
        a positive primitive cycle with no larger period and strictly smaller
        maximum, and repeat. Every admitted cycle retains the denominator
        factor 186793 and has counts (15,24); no finite sequence produces
        primitive period below 15. This concerns this rational source only.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:58:51Z
---

# theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_proof|_proof]]: A rational period-15 witness blocks every bounded dyadic two-phase seed descent, even with arbitrary transients. Proof and exact scope.

***

This is a full-conductor obstruction to a specified reconstruction
      on a fixed rational source. It covers arbitrary dyadic coefficients,
      arbitrary transient lengths and repeated maximum reductions.
      Ordinary sources are outside its hypotheses. The
      [[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|phase-gap analysis]]
      explains the integer-only supplier that remains open.

**Standing.** Author-recorded proof, tier 0. No independent verification or
Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py`. The
[[research/g0_cycles/primitive_parity_bridge/evidence/_index|evidence page]] states the finite checks and
their limits; the written argument carries the universal quantifiers.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/primitive_parity_bridge/_index|ordinary parity-bridge sketch]] still needs a supplier
of a nontrivial literal shorter integer orbit or a source exclusion.
