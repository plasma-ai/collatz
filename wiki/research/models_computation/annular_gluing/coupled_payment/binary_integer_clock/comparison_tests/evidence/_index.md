---
name: research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence
desc: "Rerunnable exact repeated-window, polynomial-comparison, delayed-overlap and recurrence first tests."
tags: []
sources: []
created: 2026-10-28T17:21:24Z
updated: 2026-12-04T04:14:33Z
---

# research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence/main.py
```

The run is single threaded and uses less than 4 GiB. `--quick` runs the same
bounded suite. Dependencies are the Python standard library, `sympy` and the
repository's `tools.Checker` and `evidence_parser`.

The entry point runs three helpers in order, each under `python -O`, and stops
at the first that fails. Each helper raises on a failed condition and writes a
JSON report into a temporary folder under ignored `output/`. The entry point
then checks these totals from the reports:

- `util/attack_separation.py`: 169403 split-window congruences and 112
  past-residue checks. The repeated-window bounds establish GH on none of the
  42 witnesses.
- `util/pade_separation.py`: 106 words tested and 106 positive comparisons
  returned, all with H<=(N+1)^2. The largest H is 869.
- `util/press_pairs.py`: on the same 106 words, 103 pairs and three comparison
  spaces of evaluation rank one with positive fallbacks. The low-order screen
  retains 1235 recurrences, none with a negative value, and 461 of them pass
  the quadratic guard. The delayed-overlap word of length 84 has evaluation
  rank one, a rational generator of denominator norm 20, no repeated state and
  its first nonbinary coefficient at index 100.

The inputs are the 42 word and source pairs in `assets/height_minima.json` of
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|the binary-clock evidence that records these source witnesses]],
read by relative path, and the fixed seeds and explicit families in the
helpers. The run uses the 42 pairs as witnesses. It does not recompute their
minima and does not certify their minimality. The temporary reports are
disposable and are never a premise.

These are finite author checks with no independent tier. They prove neither
uniform source-height separation nor positive-integer exclusion. The
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/_index|comparison tests page defines the comparisons and states what each helper tests]].
