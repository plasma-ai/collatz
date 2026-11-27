---
name: theory/g0_cycles/L2983_fractional_position_depth_mass
desc: "Fractional-position bins give an exact positive closed-source height enclosure with every depth denominator retained."
tags: []
sources: []
id: L2983
statement: >-
  Let e_0,...,e_(K-1) be positive integers, A=sum e_t, D=2^A-3^K>0, B_t=sum_(j<t)e_j, r_t=At mod K, and n_t=floor(At/K)-B_t. Let m be the first odd label of the positive rational unit source of this word. For J>=1 put M_j=sum_(floor(J r_t/K)=j)2^(-n_t). Then (3^K/(3D))sum_(j=0)^(J-1)2^(-(j+1)/J)M_j < m < (2^A/(3D))sum_(j=0)^(J-1)2^(-j/J)M_j. The bounds hold for arbitrary integer depths n_t and scale by the positive forcing under literal clearing.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# theory/g0_cycles/L2983_fractional_position_depth_mass

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2983_fractional_position_depth_mass/_proof|_proof]]: Fractional-position bins give an exact positive closed-source height enclosure with every depth denominator retained.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated implication with its hypotheses. No independent review or resolution
of the full positive-cycle target is asserted.

**Conventions.** Unit shortcut rows are x/2 at even labels and (3x+1)/2 at
odd labels. Positive odd exponents e record the complete divisions between
consecutive odd labels. Every cyclic context includes its actual closing seam.
Ordinary means every label is an integer; a rational source need not be ordinary.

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
