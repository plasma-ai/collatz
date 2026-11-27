---
name: theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer
title: "L11924: A physical-source lifetime criterion"
desc: "A physical-source lifetime criterion."
tags: []
sources: []
id: "L11924"
statement: "Let Phi(Z)=3^(v2(Z)-156)*odd(Z)+K on v2(Z) in {422,423}, at the fixed actual K. For every integer j>=1625, suppose every segment of pairwise distinct valid-input phases in I={Z>0:5 divides Z and Z=K modulo 3^266}, all below 2^((4218/5)(j+1)+1), has at most 6000(j+1)+600000 phases. Then no ordinary actual-K A/B cycle with five-divisible phases exists. A sufficient auxiliary is log2 Lambda_I(L)>=(703/5000)L-84359 for all L>=1, where Lambda_I(L) is the least member of I having L valid inputs. Neither lifetime hypothesis is proved here."
status: "proved"
tier: 0
depends_on: ["L11920", "L11923"]
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# L11924: A physical-source lifetime criterion

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_proof|_proof]]: A physical-source lifetime criterion.

***

Let Phi(Z)=3^(v2(Z)-156)*odd(Z)+K on v2(Z) in {422,423}, at the fixed actual K. For every integer j>=1625, suppose every segment of pairwise distinct valid-input phases in I={Z>0:5 divides Z and Z=K modulo 3^266}, all below 2^((4218/5)(j+1)+1), has at most 6000(j+1)+600000 phases. Then no ordinary actual-K A/B cycle with five-divisible phases exists. A sufficient auxiliary is log2 Lambda_I(L)>=(703/5000)L-84359 for all L>=1, where Lambda_I(L) is the least member of I having L valid inputs. Neither lifetime hypothesis is proved here.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape/_index|L11920 supplies the long distinct-phase low arc]];
[[theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_index|L11923 supplies its minimum-height hypothesis]].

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
