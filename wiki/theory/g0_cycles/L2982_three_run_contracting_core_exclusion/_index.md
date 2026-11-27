---
name: theory/g0_cycles/L2982_three_run_contracting_core_exclusion
desc: "A conditional ordinary-cycle exclusion for arbitrary strings of bounded-fixed-point cores with at most three remaining one-runs."
tags: []
sources: []
id: L2982
statement: >-
  Let a positive ordinary 3x+1 cycle have minimum m, K odd steps, and m<(2^18433/3)K^(17/3). Suppose one cyclic period of its positive odd exponents can be tiled by single exponents e>=2, seven-exponent words of total twelve, and single exponents one. If the unabsorbed single ones form at most three circular runs, then the shortcut cycle is 1,2. There is no bound on the number of core tokens or on their single-exponent sizes.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# theory/g0_cycles/L2982_three_run_contracting_core_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_proof|_proof]]: A conditional ordinary-cycle exclusion for arbitrary strings of bounded-fixed-point cores with at most three remaining one-runs.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated implication with its hypotheses. No independent review or resolution
of the full positive-cycle target is asserted.

**Conventions.** Unit shortcut rows are x/2 at even labels and (3x+1)/2 at
odd labels. Positive odd exponents e record the complete divisions between
consecutive odd labels. Every cyclic context includes its actual closing seam.
Ordinary means every label is an integer; a rational source need not be ordinary.

The minimum inequality is an explicit hypothesis. [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 records the qualified minimum estimate motivating it]]; this proof does not independently reverify that estimate.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/_index|evidence owner]] specifies exact inputs, arithmetic, coverage and limitations.
The written argument supplies the universal deduction.

## Roadmap

The stated result has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/_index|The source-selection sketch]] explains why its full-target application remains open.
