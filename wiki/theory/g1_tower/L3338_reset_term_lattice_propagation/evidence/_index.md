---
name: theory/g1_tower/L3338_reset_term_lattice_propagation/evidence
desc: |
  Exact cubic ranks, finite quotient exponents, recursive saturation bounds and control maps for reset term lattices.
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:53:16Z
---

# theory/g1_tower/L3338_reset_term_lattice_propagation/evidence

[[theory/g1_tower/L3338_reset_term_lattice_propagation/_index|..]]

[[theory/g1_tower/L3338_reset_term_lattice_propagation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3338_reset_term_lattice_propagation/evidence/main.py
```

The exact driver uses python-flint and the shared Checker. It checks the
five cubic minors and cross-ratio criterion on distinct rational points,
the fractional-linear and actual-cycle controls, full finite permutation
lattices through order four, and the recursive sublattice through higher
orders. Hermite transformations are checked for unimodularity; inverse
denominators give quotient exponents rather than only determinants.
The mod-7 tape retains its deficient reduction, its sign transport is
tested, and the multiplier-5 version uses mod 11. A gap-three tape
checks both the carry-factor bound and failure of a constant exponent.
Nonconvex depths and a constant initial segment test the selected
window at its original coordinates. The positive orbit from seed seven
tests full rational rank together with an actual bank M=1 and the
absence of a useful nonzero value class.
These are author checks, not an independent review or an asymptotic
height estimate. No external files or cached success output are inputs.
