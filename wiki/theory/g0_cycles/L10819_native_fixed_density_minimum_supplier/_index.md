---
name: theory/g0_cycles/L10819_native_fixed_density_minimum_supplier
desc: "The native cycle through 187 refutes same-density minimum descent even with normalized minimum above 33 and density below eight fifths."
tags: []
sources: []
id: L10819
statement: |
  For every positive odd c and every primitive positive odd integer
  3x+c cycle with all states above c, minimum m satisfying m/c>33,
  and odd-word density 3/2<A/K<8/5, there is a positive odd integer
  3x+c cycle, of arbitrary period, with minimum below m and the same
  density A/K.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T04:09:58Z
---

# theory/g0_cycles/L10819_native_fixed_density_minimum_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10819_native_fixed_density_minimum_supplier/_refutation|_refutation]]: The native cycle through 187 refutes same-density minimum descent even with normalized minimum above 33 and density below eight fifths.

***

**Standing.** Author-recorded counterexample, tier 0.
No independent review or formal verification is asserted.

**Scope.** This is a counterexample at forcing 5. It refutes the stated native extension, not ordinary 3x+1 descent or L526.

The [_refutation.md](_refutation.md) gives the complete argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|integer-return sketch]] explains its role in
cycle exclusion and preserves the unresolved ordinary-source supplier.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|exact replay]] states its finite coverage,
retained inputs and limitations. The general deductions are in the written
argument, not inferred from a passing sample.

## Roadmap

The stated refutation is complete at author standing.
The ordinary strict-return supplier remains open; this result supplies
neither a nontrivial ordinary cycle nor its exclusion.
