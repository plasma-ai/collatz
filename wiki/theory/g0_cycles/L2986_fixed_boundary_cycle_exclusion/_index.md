---
name: theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion
desc: "For each fixed rotation boundary count an effective conditional exclusion holds, using a nearest-unit rotation also at noncoprime totals."
tags: []
sources: []
id: L2986
statement: >-
  Let c=158497/100000. A primitive nontrivial positive ordinary unit shortcut cycle with A rows, K odd rows and minimum m<(2^18433/3)K^(17/3) cannot have a unit p modulo A, cyclic boundary count d of J={-pi mod A:b_i=1}, and a coprime u/q with q>=1 such that q^2|p/A-u/q|<1 and d*(ceil(c*(3dA/(2q)+q))+18435+7ceil(log2(K+1)))<A. Consequently, for every fixed d0 there is an effective K_*(d0) excluding all such cycles with K>=K_*(d0) and d<=d0 when p is the least integer at least K coprime to A. No coprimality of A,K is assumed in this consequence.
status: proved
tier: 0
depends_on: ["L2977"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion/_proof|_proof]]: For each fixed rotation boundary count an effective conditional exclusion holds, using a nearest-unit rotation also at noncoprime totals.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated implication with its hypotheses. No independent review or resolution
of the full positive-cycle target is asserted.

**Conventions.** Unit shortcut rows are x/2 at even labels and (3x+1)/2 at
odd labels. Positive odd exponents e record the complete divisions between
consecutive odd labels. Every cyclic context includes its actual closing seam.
Ordinary means every label is an integer; a rational source need not be ordinary.

**Dependency roles.** [[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977 supplies the interval/grid discrepancy and actual-phase repetition argument]].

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
