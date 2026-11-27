---
name: research/g0_cycles/nonaffine_words/source_constraints/evidence
desc: "Portable exact evidence for native half-period failures, ordinary conditional exclusions, spacing controls, period certificates and supplied nonlinear bridges."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# research/g0_cycles/nonaffine_words/source_constraints/evidence

[[research/g0_cycles/nonaffine_words/source_constraints/_index|..]]

[[research/g0_cycles/nonaffine_words/source_constraints/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_constraints/evidence/main.py
```

Default and `--quick` run the same nine groups. Arithmetic is exact
integer or rational; dependencies are Python's standard library, the
repository's `tools.Checker` and `evidence_parser`, and the retained
state dictionary constructors under `state_rewrites/evidence/util/`.
Expected runtime is under two minutes on a normal workstation; no network,
PDF, symbolic algebra package, private data or saved success output is used.
Every obligation remains active under `python -O`. A failed group makes
the entry point exit nonzero.

The exact inputs in `assets/` are word witnesses selected by bounded
search, not a claimed complete cycle census. Both conductor formulas,
every literal edge, actual primitive periods, extrema and guards are
recomputed. `native_words.json` also records exact expected extrema and
finite-scope counts; these are compared with fresh computations, never
treated as a success certificate. Other finite domains and the explicit
state dictionaries are specified in the code.

| Group | Mathematical obligation |
|---|---|
| `half_period_failure` | L2822: all 149607 candidate odd minima, every period below 50 and every clock via the exact product bound; unique period-40 target |
| `flexible_half_controls` | All 13 supplied half sources, their full plus cancellation, all proper cyclic cuts and explicit smaller native targets |
| `ordinary_local_inputs` | L2823: exact period bounds through 1023, all odd starts below 330750 reaching 1, tail constants and native surgery controls |
| `balanced_family_inputs` | L2824: all 91 finite source words below period 4096 and dictionary constants; additional sampled complexities are diagnostic |
| `spacing_witnesses` | Strict CRT gain and every full pairwise 2,3-adic comparison on the three exact escapes |
| `native_period_certificates` | L2825: three native witnesses, every permitted smaller-period clock, coprimality with the full conductor and ordinary fallback bounds |
| `prime_power_scope` | L2825: primality, exact order, discrete-log witness and every smaller-period residue through the stated power limit |
| `literal_seed_repairs` | All stated centered and gap seeds, complete returns, terminal tests, inverse word edits and full factor cancellation in the transfer chain |
| `nonlinear_bridges` | L2826: 14 supplied pairs, every literal edge and symbolic coefficient row, full return closure and positivity/nonconstancy/rank controls |

All nine groups pass under `python -O` in the author replay. This is
executable author evidence, not independent verification. The infinite
family and ordinary-transfer conclusions require the written reductions
and their explicit logarithmic hypothesis. The state-power formula is
proved symbolically; numerical real powers are never used for acceptance.
No result here proves uniform ordinary source coverage or L526.
