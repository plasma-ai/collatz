---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence
desc: Exact checks of balanced modules, mechanical pair certificates, bounded coefficients and literal controls, with reconstructible inputs.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/main.py
```

The default is the full finite check, with no reduced mode. Integer and
Fraction arithmetic check the exposed module counterexample, 2734
eligible words from a specified 3000-draw census, 2846 mechanical
cells with K<=150, every pair and distinct-support simple quartet of
the 3073 near-return word, five sparse weighted repairs, seven bounded
coefficient repairs, and eight literal controls. Obligations remain
active under `python -O`. Runtime is normally below one minute and
memory below 1 GiB. Dependencies are the standard library and the
repository's Checker and argument parser.

All small words are deterministically reconstructed from the literal
seed, multiplier, forcing and length tuples in `main.py`. The long word
is read from the existing corpus input
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`.
Its role is the
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|all-rank
simple-four-value counterexample repaired here by unequal weights]].
The present checker verifies its bounded repair; the complete absence
claim belongs to that claim's separate full checker. No cached output
or scratch file is consumed. Coefficient vectors are reconstructed
exactly, so a separate dump is unnecessary.

The mathematical scope and tables are on the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|owning
research page]]. Finite checks do not prove a uniform strict supplier,
and successful execution does not independently review the proofs.

`util/README.md` describes the files in `util/`.
