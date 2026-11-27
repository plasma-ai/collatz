---
name: theory/g2_divergence/L13011_native_placement_intervals
title: "Exact intervals for native placement"
desc: "Both endpoint denominators give a convex placement interval; real contraction repairs a finite pure-native obstruction without supplying H2 forcing."
tags: []
sources: []
id: L13011
statement: |
  Let q=2^e3^f U/V>0 with e,f integers and U,V positive integers,
  coprime to each other and6, and
  q_k=q(2^19/3^12)^k for integer k>=0. At actual cut t its leading is
  V*2^max(t-e-19k,0)*3^max(12k-s_t-f,0). For the multiplier
  M/Q=1247*2^23/3^21, the outgoing leading is
  (V/gcd(V,1247))*2^max(t-e-19k-23,0)*3^max(12k-s_t-f+21,0).
  At fixed current and terminal cuts, the complete current/terminal leading,
  value and price constraints with C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16
  and4Jstar<X form an integer interval in k, possibly empty; this includes
  the current auxiliary q_k/2. Support and acquisition remain separate.
  For the source and qB at104 of L13010, no qB*(2^19/3^12)^k for any integer
  k>=0 pays this target at any cut105..148. The actual contracted output at112
  instead supports L13010's18-exchange schedule through126.
status: proved
tier: 0
depends_on: ['L12988', 'L13010']
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Exact intervals for native placement

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13011_native_placement_intervals/_proof|_proof]]: Author-recorded proof of L13011, with finite coverage and remaining implications explicit.

[[theory/g2_divergence/L13011_native_placement_intervals/evidence/_index|evidence/]]: Exact reproducible checks for the computational clauses of L13011.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) gives the argument and its scope. No independent verification, formal proof or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the original-row denominator and price dictionary]]; [[theory/g2_divergence/L13010_supported_contraction_preparation/_index|L13010 supplies the fixed source and acquired preparation endpoints]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13011_native_placement_intervals/evidence/main.py
```

Default and `--quick` have identical coverage. The program checks both native denominator formulae, the44 all-k exclusion certificates, exact placement grids and complete row/price/support replays for both positive schedules. It takes under a second on one thread and imports the explicit ratio checker retained with L13010. The general interval theorem is proved in prose.

## Roadmap

The stated result is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|The source-exchange sketch retains the separate whole-H2 acquisition gap]].
