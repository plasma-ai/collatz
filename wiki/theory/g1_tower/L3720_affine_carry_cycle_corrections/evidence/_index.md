---
name: theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence
title: Exact evidence for affine carry-cycle corrections
desc: Complete rational replay of cycle Grams, mixed-window corrections and signed source-prefix balances, with all terminal coefficients retained.
tags: []
sources: []
created: 2026-10-27T15:45:00Z
updated: 2026-10-27T15:50:47Z
---

# Exact evidence for affine carry-cycle corrections

[[theory/g1_tower/L3720_affine_carry_cycle_corrections/_index|..]]

[[theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence/main.py
```

Allow three minutes, one thread and 4 GiB. The full declared finite domain
also runs with `--quick`. Nothing is written. Checks remain active under
`python -O`. All comparisons are exact integers or fractions; displayed
decimals in the mathematical pages are rounded summaries.

The four input files in `assets/` hold exact finite witnesses and expected
energies. `cycles.json` covers eight abstract cycle Grams, seven actual
source Grams and repetitions to four ternary and three quinary levels.
`mixed_windows.json` covers joined odd windows and complete projected
gradients at sources 65535, 27, signed 17 and quinary 21845.
`prefixes.json` covers every cut of five fixed final-source spaces,
including the indefinite update at source 1. `relations.json` specifies
seven bounded searches with cardinality, time and spatial sum retained.

The driver reconstructs every source with integer arithmetic, resolves
normal equations, multiplies complete polynomials, and compares all
energies, boundary costs and savings with the retained rational inputs.
It also checks the minimum-order enumeration, exact inverse formulas at
rational z, the 18 singleton residues modulo 4096 and periodic multipliers
for positive signed and quinary cycles. The matrix solver is shared with
the sibling L3717 evidence; all additive polynomial arithmetic is local.

This is author replay of finite cases. The general identities are proved
on the mathematical pages, and the cofinal source estimate remains open.
