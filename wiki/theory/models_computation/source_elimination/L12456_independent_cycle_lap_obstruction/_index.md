---
name: theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction
title: "Independent cycle laps preserve two rational merger roots"
desc: "Two half-rank numerical meetings admit arbitrary independent cycle laps, but their full defects keep only the original nonordinary rational root."
tags: []
sources: []
id: L12456
statement: >-
  For source z-10 and donor 3^k z-10, consider (z_a,k,s,t)=(425/49,-4,2,15) and (5265/601,-7,0,9). At z=z_a the displayed literal clocks meet on source cycles of lengths 5 and 7, with multipliers M=81/32 and 729/128. Their affine coefficients in z are respectively (alpha,gamma)=(9/4,81/32768) and (1,1/13824). Appending m and n full cycles to the source and donor, for arbitrary nonnegative integers m,n, gives full defect (alpha M^m-gamma M^n)(z-z_a), whose coefficient is never zero. Thus these particular independently repeated words have no numerical root at an ordinary packet power z=3^A. No other donor or parity branches are excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# Independent cycle laps preserve two rational merger roots

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/_proof|_proof]]: Two half-rank numerical meetings admit arbitrary independent cycle laps, but their full defects keep only the original nonordinary rational root.

[[theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/evidence/_index|evidence/]]: Reconstructs four specified rational source/donor pairs through their complete eventual cycles, both meeting clocks and affine coefficients, and the four full signed-map control cycles. The all-lap exclusion uses the prime-valuation proof.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The prescribed-source selector and the full
Collatz conjecture remain open.

**Dependency roles.** The two cycles, affine coefficients and prime-exponent obstruction are computed and proved directly; no external theorem or general classification of rational orbits is used.

## Roadmap

The stated proposition has no open proof obligation. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|carry and clock selection argument]]
places it in the complete merger sketch and states the ordinary input
still missing from that sketch.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/evidence/main.py
```

Reconstructs four specified rational source/donor pairs through their complete eventual cycles, both meeting clocks and affine coefficients, and the four full signed-map control cycles. The all-lap exclusion uses the prime-valuation proof. A successful run confers no independent verification tier.
