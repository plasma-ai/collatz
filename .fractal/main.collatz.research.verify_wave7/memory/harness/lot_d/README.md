---
name: harness/lot_d/README
desc: Exact localization-ring convention refuter for DICHOTOMY.
tags: [verification]
sources: []
created: 2026-07-31T23:59:00Z
updated: 2026-08-01T00:21:08Z
---

# harness/lot_d/README

Run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_d/verify_dichotomy.py --steps 24`

Expected-failing input:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_d/verify_dichotomy.py --steps 24 --pretend-r6-is-contentful`

This leg uses localization-unit/ideal arithmetic and the explicit integrality
vector only.  It does not use the author's Lagrange--Gauss reduction or the
wave-5 Minkowski residue-box enumeration.
