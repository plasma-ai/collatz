---
name: g2_divergence/div/L536_corridor_entrance_band_package/evidence
desc: |
  Exact finite checks for L536's displayed constants: rational
  enclosures of log2(3), x*, and the ceiling slope; bracket ordering
  and deficit tests; the entropy reciprocal; and coefficient-shape
  consistency for Theorem U.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/div/L536_corridor_entrance_band_package/evidence

[[g2_divergence/div/L536_corridor_entrance_band_package/_index|..]]

[[g2_divergence/div/L536_corridor_entrance_band_package/evidence/main.py|main.py]]:
exact integer/`Fraction` checks of the constants that can be checked
from the displayed prose alone.

***

Run from the repository root after installing the shared `tools`
package:

```sh
python math/g2_divergence/div/L536_corridor_entrance_band_package/evidence/main.py
```

Expected runtime is a few seconds. All verdict paths use integer or
`Fraction` arithmetic; decimal strings are parsed as exact rationals
and floats are used only for diagnostics. Exit 0 means these displayed
constant relations passed. It is not an independent verification of
the tilt-survival theorem, ceiling theorem, cocycle bracket
certification, Theorem U, Corollary EB, or Lemma ST.

In particular, this evidence does not reconstruct the n=1200 cocycle
or its asserted factor-enumeration complexity. The
\((h_\infty-\overline h_W)W^2>0.8\) check is the conservative
displayed-deficit shadow permitted by the four quoted intervals, not a
substitute for the source's definition of \(\delta\).
