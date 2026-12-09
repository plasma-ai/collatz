---
name: theory/models_computation/annular_gluing/L5726_exit_height_descent
title: "Ordinary height descent at the first horizon exit"
desc: "Refuted even with a failed first rank comparison and no certificate from the closed original prefix: an exact literal exit can be larger than its source."
tags: []
sources: []
id: L5726
statement: "For every positive odd source m>1 of the literal 3n+1 shortcut with R(Sm)>=R(m), let j_0=max{t:A_t<=floor(log2(m^16))}. Then S^(j_0+1)(m)<m."
status: refuted
tier: 0
depends_on: [L5007, L5721]
created: 2026-10-27T13:01:28Z
updated: 2026-12-09T08:08:24Z
---

# Ordinary height descent at the first horizon exit

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5726_exit_height_descent/_refutation|_refutation]]: Refuted even with a failed first rank comparison and no certificate from the closed original prefix: an exact literal exit can be larger than its source.

[[theory/models_computation/annular_gluing/L5726_exit_height_descent/evidence/_index|evidence/]]: Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim.

***

The [refutation](_refutation.md) uses the unchanged integer
\(m=51173735510107\). Its first rank drop is at time 6, while its
first original-horizon exit is the larger integer 54194779318049.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007 specifies the finite rank]];
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721 specifies the sharper prefix certificate used to check that the example is deep]].
The extra deep property is not needed to refute the displayed universal
statement, but prevents that restriction from repairing it.

**Standing.** Author-recorded exact computational refutation, tier 0.
The exit's rank does decrease. The proposed universal exit-rank
comparison remains open, as described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the profile-comparison repair]].

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5726_exit_height_descent/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes finite checks from the general argument.

## Roadmap

The stated refutation of universal exit-height descent is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the universal exit-rank comparison repair in [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical profile-comparison analysis]] remains open.
