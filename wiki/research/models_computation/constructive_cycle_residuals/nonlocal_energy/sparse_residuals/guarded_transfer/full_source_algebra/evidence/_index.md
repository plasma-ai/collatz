---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence
desc: "Exact finite replay of algebraic repairs, norm collisions, cylinder witnesses and exploratory spectral displays."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/main.py
```

The default and `--quick` run the same finite coverage, one process at a
time. Expected runtime is about ten seconds on one processor. Dependencies
are `tools`, SymPy and gmpy2 from the repository environment. `python -O`
preserves every mathematical obligation. All generated JSON and logs go
to ignored `output/`; no cached output is a premise.

## Inputs and checked clauses

The six helpers contain the complete small exponent words and exact
expected witnesses. Their source constructor retains the original integer
D and checks divisibility of every recurrence step and exact closure.

- `algebra_tests.py` checks the smaller and full-rank identities, corrected
  norms, full-rank coordinate integrality and direct modular transport.
  The finite domain is 1389 noncoprime primitive cyclic representatives
  with K=2,...,8, K+1<=A<=2K+1 and D>0; 1167 lose integrality data
  in the smaller encoding. Explicit calibrations and native controls are
  also checked.
- `norm_tests.py` checks prime factors at D=1631 and enumerates 7951
  primitive cyclic representatives with K=2,...,10 and the three weights
  starting at ceil(K log2(3)). It checks the eleven t=0 collisions and
  the single t=0,1 collision. Cell counts and word-count/D are exploratory
  observations, not a proven distribution law.
- `prime_family_tests.py` checks polynomial resultant factorization modulo
  full D, the leading coefficient, agreement with exact determinant norms
  and the large-prime conditional detector on seven specified full words.
- `cylinder_tests.py` checks the full six-letter source, interval, literal
  coefficients, exact residual and coefficient costs of L9671.
- `compile_tests.py` replays eight literal full-D rounder outputs and
  fifteen native/repeated source norm controls at shifts -1,0,1,2.
- `spectral_tests.py` checks exact recurrence and closure before producing
  192-bit MPFR exploratory values. Its small fixtures include the two
  calibrations, four native cycles, terminal repetitions, the noncoprime
  witness and four dilute words. It also reads the unchanged full exponent
  arrays at `../evidence/assets/near_critical_word.json` and
  `../mixed_fibres/evidence/assets/complete_word.json` relative to this
  topic. They have lengths 15601 and 190537. The input paths resolve from
  the helper, not the working directory.

The norm arithmetic is integer Bareiss elimination and exact SymPy
resultants. Spectral approximation checks are labeled numerical consistency
checks: they do not certify inequalities or replace L9669's proof.
The driver checks finite coverage and displayed exact witnesses in addition
to propagating every helper failure. No finite pass proves the ordinary
supplier. These are author checks, not independent verification.

`util/README.md` describes the files in `util/`.
