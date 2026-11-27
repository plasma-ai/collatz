---
name: theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds
title: "L11923: Cycle height and denominator bounds"
desc: "Cycle height and denominator bounds."
tags: []
sources: []
id: "L11923"
statement: "For a positive-closing word of length m>=1 at a=3^266,b=2^422, D=Q-P satisfies D>2^(408m-113)>(K/5)*5^m. Every positive actual-K closed orbit has log2(Z_min)<3463/10+(143/10)log2(m). These bounds consume Rhin's published effective measure through L328. Consequently the coprime-count three-jump class of L11914 has no ordinary cycle at offset K/5."
status: "proved"
tier: 0
depends_on: ["L328", "L11914"]
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# L11923: Cycle height and denominator bounds

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_proof|_proof]]: Cycle height and denominator bounds.

***

For a positive-closing word of length m>=1 at a=3^266,b=2^422, D=Q-P satisfies D>2^(408m-113)>(K/5)*5^m. Every positive actual-K closed orbit has log2(Z_min)<3463/10+(143/10)log2(m). These bounds consume Rhin's published effective measure through L328. Consequently the coprime-count three-jump class of L11914 has no ordinary cycle at offset K/5.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the published Rhin bound]];
[[theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_index|L11914 supplies the three-jump full-gcd bound]].

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed.

## Roadmap

This stated claim is closed at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|escape-supplier argument]] explains its role
and the remaining arbitrary-switch gap; it does not promote this result to
ordinary-cycle exclusion.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] specifies the finite checks
and their limitations.
