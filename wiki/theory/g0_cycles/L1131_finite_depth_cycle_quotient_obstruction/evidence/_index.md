---
name: theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence
desc: >-
  Exact finite diagnostics for the four-step inverse branches, balanced
  integer prefixes, affine cycle controls and observation-kernel witness.
tags: []
sources: []
created: 2026-10-24T13:06:49Z
updated: 2026-10-24T13:06:49Z
---

# theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|..]]

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence/main.py
```

The complete diagnostic uses standard-library integers and fractions with
the repository checker and normally takes a few seconds or less. It tests
all 1334 roots $1\le y\le2000$ prime to three, balanced prefixes of
lengths $4,8,16,32,64$, six specified positive affine cycles, and the
integer-coefficient observation-kernel witness. Inputs are defined in the
program; no discovery output or external file is needed. There is no
reduced-coverage mode, and failures remain failures under `python -O`.

These finite checks support the literal constructions used by the claim and
the linked research analysis. The infinite range, kernel, spectral-growth,
and weighted-space assertions rely on their displayed proofs, not on a
finite census. This is author evidence without independent verification.
