---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/evidence/coverage
title: Structured-window evidence coverage
desc: |
  Exact domain, input provenance, runtime and limitations for the structured-window checker.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Structured-window evidence coverage

Run from the repository root in its prepared environment:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/evidence/main.py
```

The default and `--quick` perform the same complete finite checks; optimized
Python keeps every guard active. A run takes about one second and completed
under a 1 GiB ceiling. Arithmetic is integer or
`fractions.Fraction`; dyadic bands and upper mechanical prefixes use exact
bit lengths. The checker imports Python's standard library and calls the
repository's `tools.Checker` and `tools.evidence_parser`, defined in
`tools/core/harness.py`. Importing the `tools` package also loads its CLI
and wiki dependencies from the prepared environment specified by
`pyproject.toml` and `uv.lock`. All assets resolve relative to `main.py`.
No PDF, network service, numerical logarithm, external source
computation, private path or discovery script is an input.

| Input | Provenance and exact finite coverage |
| --- | --- |
| `assets/inputs.json`, diagnostic | The seven-site mechanical decoration defined on the route page. Reconstructs all 128 labelled words, every proper cyclic factor and every pair of its occurrences, all exact carries, actual heights/ranks, spacing failures and the original gcd. |
| `assets/diagnostic.csv` | Joint witness rows computed by Plasma AI from that construction. Every entry is freshly recomputed and compared, including failed predicates; this is not a saved success report. |
| `assets/inputs.json`, three-band control | A retained word found by a decoration-neighborhood probe. Checks every affine row, all proper repeated-factor pairs and all completely stripped pairs. The discovery search is not a premise. |
| `assets/inputs.json`, complete-pair control | The existing rational control in the word-sensitive selection route's `permutation_carries.md`. Rechecks all 136 pairs and its actual closed rank, carry, height and endpoint data. |
| `assets/inputs.json`, integer path | The exact 17-step nonclosing integer realization of diagnostic mask 0010111. Rechecks every state, exponent, band, rank, spacing condition and full closing defect. |
| `assets/inputs.json`, excursions | The 23, 25, 27 first-return witnesses, the earlier return from 11, and inversion parameters 4, 6, 20, 100. Rechecks complete labels, entrance cylinders, intermediate guards, rank reordering and height costs. The unbounded inversion assertion uses the written formula. |
| `assets/integer_window_family.json` | A generative witness for the analytic construction by Plasma AI: 128 disjoint windows, seven coding sites, prime length 3271 and an integer entrance lift. Reconstructs all 3272 states, exact exponents, both bands, single-word factors, rank-label changes and the failed closing row. |

No source floor is used by these finite checks. They do not certify the
analytic counterfamily, the partition lemma or the aligned-gap equivalence;
those require the [written arguments](../arguments.md). The diagnostic has
no integral row, the closed controls are rational and the integer paths
do not close. The path spread is never substituted for the closed rational
spread in the supplier.

The program raises explicit failures before recording each aggregate pass
and exits with `checker.finish()`. A malformed mechanical seed must fail:
changing its first letter from 1 to 2 makes `check_diagnostic` raise
`ValueError: mechanical seed`, including under optimized Python. Input
discovery and finite success do not establish the unrestricted supplier.
