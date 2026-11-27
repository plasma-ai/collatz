---
name: theory/g0_cycles/L2177_terminal_positive_moment_hull
desc: >-
  L2177: One four-state hull permits only its source at every real period, while explicit signed mass-nine weights escape it.
tags: []
sources: []
id: L2177
statement: >-
  For Y=(85,151,125,211), e=(1,2,1,3) and the map 3x+47, the moment hull is the triangle with vertices (85,2),(125,2),(211,8). Every periodic real trajectory satisfying 3z_t+47=2^(f_t)z_(t+1), f_t>=1 integral, and (z_t,2^(f_t)) in this hull is a repetition or cyclic shift of Y. Nevertheless the cycle (101,175,143,119), with word (1,2,2,2), has mass-one signed weights with denominators dividing nine on Y, both exact moments, and balanced corrections; all its values are strictly inside the source value interval.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2177_terminal_positive_moment_hull

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2177_terminal_positive_moment_hull/_proof|_proof]]: Complete author-recorded proof, with exact hypotheses, controls and limitations.

[[theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence/_index|evidence/]]: Exact four-round interval certificate and signed mass-nine repair for L2177.

***

The [proof](_proof.md) gives the exact argument and its scope. This is an
author-recorded result, tier 0; it has no independent review or Lean warrant.
It supplies no whole-target solution of L526.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure sketch]] states how this result changes
the attempted integer cycle replacement and what remains unproved.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence/main.py`.
The entry point checks the literal certificate using exact arithmetic.
The proof explains the finite-to-all-period or finite-to-all-mass deduction.

## Roadmap

The stated result is complete at author standing. The linked research sketch
retains the separate unit-specific recurrence or closed-return obligation.
