---
name: research/g0_cycles/global_large_reversal_returns/winding_order/evidence
desc: "Exact replay for two winding families, the unequal-order integer cycle, common residue lifts, and seed-shadow failures."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# research/g0_cycles/global_large_reversal_returns/winding_order/evidence

[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/winding_order/evidence/main.py

The entry point uses the shared checker and explicit exception checks which
remain active under Python optimization. There is no cached-success input
and no quick subset. All calculations use exact integers or rational numbers;
expected runtime is under one minute.

The helpers can also be run individually to print exact winding and
congruence diagnostics. The large non-unit forcing and its initial
ordinary value are regenerated from their integer formulas rather than
held as opaque output.

## Scope

- [winding.py](util/winding.py) derives the two actual affine words,
  checks the conductor eliminations and exact tail comparisons for
  [[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|L2068]]
  and [[theory/g0_cycles/L2069_constant_height_two_run_divisor/_index|L2069]],
  and checks all finite remaining pairs. It replays the 471-letter paired
  witness and directly checks its 942-step ordinary return for
  [[theory/g0_cycles/L2070_constant_height_order_free_divisor/_index|L2070]].
- [congruence.py](util/congruence.py) constructs the complete 45-vertex
  difference graph with every outgoing reversal, and replays the common
  positive paired lifts of
  [[theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_index|L2071]].
  The largest has 49923 letters. Endpoint equality is explicitly rejected:
  every lift strictly descends and closes only modulo its specified modulus.
- [shadow.py](util/shadow.py) replays
  [[theory/g0_cycles/L2072_height_modulus_shadow_clock/_index|L2072's]]
  boundary examples and parameterized tests, verifies the coupled formulas
  on an exact finite grid, and retains all size/width and local-pair witnesses
  stated on the [seed-shadow page](../seed_shadow.md).
  It also re-derives the named $3x-1$, $5x+1$, negative $3x+1$ and
  forcing-59 control cycles.

The infinite family exclusions consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective logarithm bound]],
with its independently reviewed normalization and published source proof
not verified in the corpus. The program checks the integer tenth-power
cutoffs, not that source proof. The H31 modular coefficient calculation
consumes the actual word from
[[theory/g0_cycles/L2002_height_31_walk_classification/_index|L2002]];
it does not repeat the full classification or claim new height coverage.

The parameter grids test identities whose unbounded proofs are on the
claim pages. They are not finite substitutes for those proofs. The seed
prefixes do not assume termination of arbitrary seed orbits.

These are author checks. Passing them neither awards an independent tier
nor excludes the residual unit-forcing ordinary sources.
