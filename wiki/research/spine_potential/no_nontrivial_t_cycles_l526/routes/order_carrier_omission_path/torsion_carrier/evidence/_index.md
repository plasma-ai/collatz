---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/evidence
title: "Evidence for the torsion carrier"
desc: |
  Exact determinant, quotient, complete-basis and ideal-membership
  controls for the all-cell carrier, including a noncoprime word
  whose shorter norm loses a factor 59.
tags: []
sources: []
created: 2026-10-20T17:50:00Z
updated: 2026-10-20T17:59:41Z
---

# Evidence for the torsion carrier

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/evidence/main.py
```

The full deterministic check normally takes under a second. It uses
standard-library integer and rational arithmetic and the repository's
`Checker`; no computer algebra package or source theorem is required.
It supports `python -O` and writes no files.

The bounded domain is \(1\le K\le10\), \(K<A\le2K\), with both signs
of \(\Delta\). It checks all positive words in those cells for \(K\le5\)
and two specified extreme words for the other cells: 55 cells and
425 word instances. All inputs are generated explicitly in the checker.
Each cell checks the determinant and quotient images; each word checks
the complete basis transversal, recovery of the numerator modulo
\(|\Delta|\), and integral membership by rational matrix inversion.

Separate controls cover the retained \((6,10)\) word, a true trivial
plus cycle, an attained \(3x-1\) cycle, and the wrong extension obtained
by discarding the finite-order coordinate. The checks do not establish
the unbounded norm identity by enumeration; its proof is on the owning
page. No short unit relation or cycle exclusion is checked.
