---
name: theory/g1_tower/L3287_coupled_phase_pade_moments/evidence
desc: |
  Exact cancellation, moment parametrization, primitive values, and
  finite mixed-shift cone witnesses, with all arithmetic normalizations.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3287_coupled_phase_pade_moments/evidence

[[theory/g1_tower/L3287_coupled_phase_pade_moments/_index|..]]

[[theory/g1_tower/L3287_coupled_phase_pade_moments/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3287_coupled_phase_pade_moments/evidence/main.py
```

The driver uses python-flint exact integer and rational arithmetic and
the shared Checker. Every obligation remains active under `python -O`.
It reconstructs the three-phase seed through the retained L3000 core,
not a cached success file or a machine-local path.

The default run checks geometric derivative products, all cancelled
coefficients, both point conditions, agreement with direct rational
elimination, complete denominator/content normalization, and nonzero
modular evaluations. Both signs and multipliers three and five occur.
The displacement test retains the automatic nonperiodic countermodel.
Single-form and larger-kernel tests reproduce the height difficulties.
The 60 mixed-shift cases check exact unimodular Hermite/reduction
transformations, actual valuations after primitive division, positive
coefficient witnesses, and rational real-error enclosures. The three
named full-shift witnesses are checked individually.

`--quick` reduces the moment degrees and runs twenty mixed-shift cases
at degree four; all sign and multiplier controls remain. Expected
runtime is seconds for quick mode and about ten minutes for the full
grid, dominated by the largest rational systems. The infinite rank/sign
conclusions are proved analytically, not
inferred from these tests. No reduction is certified globally shortest,
and the finite compatible residues are not positive integer realizers.
