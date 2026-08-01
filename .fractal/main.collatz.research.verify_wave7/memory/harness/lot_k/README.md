---
name: harness/lot_k/README
desc: Exact affine-cylinder sign refuter for KAPPA.
tags: [verification]
sources: []
created: 2026-07-31T23:59:00Z
updated: 2026-08-01T00:21:08Z
---

# harness/lot_k/README

Run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_k/verify_kappa.py --depth 12`

Expected-failing input:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_k/verify_kappa.py --depth 12 --expect-page-sign`

This route uses only integer affine-cylinder recurrence and residue enumeration.
It neither sums the Bernstein series (the author route) nor uses the wave-5
common-denominator/exponent or literal-periodization routes.
