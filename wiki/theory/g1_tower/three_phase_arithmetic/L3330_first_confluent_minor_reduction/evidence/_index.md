---
name: theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/evidence
desc: Exact small homogeneous minors, formal-variable first-confluent determinants, sign controls and the zero-order support comparison.
tags: []
sources: []
created: 2026-10-26T14:35:30Z
updated: 2026-10-26T14:35:30Z
---

# theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/evidence

[[theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/evidence/main.py
```

The driver rebuilds the recurrence and its derivative over finite fields,
and computes each first-confluent determinant over the polynomial ring
with X formal. Fraction-free divisions are checked. It compares the
zeros with the smaller homogeneous determinant, and checks the exact
power of X-eta kappa when that determinant is nonzero. The fixtures
include all six primitive seventh roots modulo 29 at k=7, selected
orders modulo 29 and 71, both signs, and a multiplier-five control.
It also evaluates L3051's explicit F at 128 and computes its gcd with
2059. Python-FLINT and the shared Checker are the only dependencies.

These are deterministic finite checks. The all-order identity rests on
the proof, and neither the driver nor the identity gives an upper bound
on the weighted specialized surplus. All checks remain active under
`python -O`. The quick option has the same bounded coverage.
