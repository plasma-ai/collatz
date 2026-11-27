---
name: theory/g0_cycles/L2389_quadratic_coordinate_reach
desc: "Full localized reach of quadratic half coordinates, with both conductor orientations retained."
tags: []
sources: []
id: L2389
statement: |
  For an omitted-parity rational unit-forcing 3x+b cycle, b in {1,-1},
        let q be its reduced denominator, O=Z[sqrt(d)][1/6], and S_j the
        quadratic half coordinates of L2380. If L is the Z[1/6]-span of O
        and all S_j, then L=O+Z[1/6]S_0=O+O*S_0,
        L intersect sigma(L)=O, and L+sigma(L)=q^(-1)O. The last module
        is exactly the reach under localized linear combinations, O offsets,
        O units and conjugation. In particular an ordinary source has reach O.
status: proved
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:58:51Z
---

# theory/g0_cycles/L2389_quadratic_coordinate_reach

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2389_quadratic_coordinate_reach/_proof|_proof]]: Full localized reach of quadratic half coordinates, with both conductor orientations retained. Proof and exact scope.

***

The dependency on
      [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380]] is its
      exact coordinate and full-conductor construction. This theorem
      computes the whole reachable module, rather than one coordinate's
      norm class. The equality of reachable sets for ordinary sources
      does not prohibit a source-dependent choice of an element.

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
