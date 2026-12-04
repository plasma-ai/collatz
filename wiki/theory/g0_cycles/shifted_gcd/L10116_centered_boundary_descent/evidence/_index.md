---
name: theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/evidence
title: "Evidence"
desc: "Exact endpoint comparisons and ordinary boundary controls."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/evidence/main.py`
from the repository root. Runtime is under two seconds. Both modes check
all 28 rational endpoint inequalities, the forced short coasts, the
ordinary small inputs and the 24 retained L10115 excursion identities.
The latter input is read from L10115's adjacent evidence assets. The
retained table is checked against exact recomputation. The proof supplies
the arbitrary-length reduction; this program does not enumerate all words.
