---
name: theory/g0_cycles/L9052_finite_boundary_coset/evidence
desc: "Seven complete fixed-coset searches, exact affine certificates, rotations, repetitions and native controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# theory/g0_cycles/L9052_finite_boundary_coset/evidence

[[theory/g0_cycles/L9052_finite_boundary_coset/_index|..]]

[[theory/g0_cycles/L9052_finite_boundary_coset/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L9052_finite_boundary_coset/evidence/main.py
```

The integer/Fraction checker enumerates every normalized initial state
for the seven source/multiplier pairs declared in main.py. It checks
both coefficients of each accepted edge and complete identity, source
denominator bounds, complete gcds, all rotations, double and triple
presentations, and strict original primitive ranks where applicable.
It also retains the signed and multiplier-five native cycle controls.
The two negative searches are conclusions only within the theorem's
fixed anchor, multiplier and source-cut scope. The finite loops supplement
the normalization proof; they do not prove arbitrary supplier coverage.
Allow a few seconds and less than 1 GiB; no external inputs or outputs.
