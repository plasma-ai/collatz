---
name: theory/g1_tower/L3454_positive_integer_root_minimum/evidence
desc: Exact finite root-guard comparisons and rational-bank controls, including the specified 256/6561 evaluation.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3454_positive_integer_root_minimum/evidence

[[theory/g1_tower/L3454_positive_integer_root_minimum/_index|..]]

[[theory/g1_tower/L3454_positive_integer_root_minimum/evidence/main.py|main.py]]: ...

***

The driver checks 200 deterministic integer lattices in the ordinary and
source-aligned metrics against bounded exact enumeration. This tests the
formula; the all-order minimum theorem is the written angle argument.
Forced positive-root controls exercise the second Gauss branch. The cycle
and contact-boundary witnesses test the two stated missing hypotheses.

The full kernel in `assets/rational_digit_control.json` is checked at its
actual specified point 256/6561. This is a bounded-digit rational control,
not an assertion that its coefficients are an actual reset word.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3454_positive_integer_root_minimum/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
