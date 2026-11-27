---
name: theory/g1_tower/L3480_nonlinear_orbit_certificate/evidence
title: Finite nonlinear certificate controls
desc: Exact replay of retained polynomial auxiliaries on integer orbit prefixes, including signed and multiplier-five controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T14:45:53Z
---

# Finite nonlinear certificate controls

[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|..]]

[[theory/g1_tower/L3480_nonlinear_orbit_certificate/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3480_nonlinear_orbit_certificate/evidence/main.py`
from the repository root. The full deterministic check takes a few seconds,
uses Python integers and rational numbers, and requires only the repository's
Python environment. There is no reduced mode.

The asset `assets/auxiliaries.json` contains exact integer kernel vectors
found by lattice reduction. Discovery is not trusted: the checker recomputes
the actual integer orbits, word coefficients, polynomial products, window
equations, certificates, and coefficient content from the retained vectors.
No lattice-basis completeness or successive-minimum assertion is made.

The nine controls include auxiliary degrees one through four, p=3 and p=5,
both offset signs, and periodic orbits through 5 and 17 for 3x-1 and through
1 for 5x+1. The positive size bound is checked only for offset +1, as stated.
Every required identity is exact. A changed coefficient is required to break
the window, and the periodic controls must leave their certificates zero.

These are finite author checks of
[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|L3480's formulas]].
The infinite conditional exclusion follows from its written proof, not from
these samples. No infinite short nonzero family is certified.
