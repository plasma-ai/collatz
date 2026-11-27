---
name: theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence
title: Exact finite controls for block-map rigidity
desc: |
  Exhaustive widths 1–4 rational rejections, zero-gap boundary checks,
  constructed positive inverse witnesses, and signed and quinary controls.
tags: []
sources: []
created: 2026-10-26T08:32:37Z
updated: 2026-10-26T08:32:37Z
---

# Exact finite controls for block-map rigidity

[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|..]]

[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/main.py|main.py]]: ...

***

These are author checks of
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280's arithmetic formulas and finite calibration]].
The unbounded rigidity argument is in its proof; no finite census is used to
infer an arbitrary-width classification.

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/main.py
~~~

The full and quick modes have identical scope and normally take a few seconds.
Only exact Python integers, rational fractions, the shared Checker and the
local files below are required. There is no file output.

The driver reconstructs the output of every rule of widths 1 through 4 using
the full affine prefix and the fixed point of its complete output period.
It excludes every nonprojection using positive sources at most 3, 9, 27 and
27, respectively. Each rejected output is replayed through its preperiod and
a full period. Rules are encoded by using the input block as a binary integer,
earliest input bit most significant, and taking that numbered bit of the rule
code as output.

The zero-gap tests check 21,756 separated words, including empty prefixes and
the shortest permitted gap, and 3,586 projection suffix identities through
width 8. These are formula controls, not larger rule censuses. The local gap
construction also produces complete positive inverse chains rejecting the
run-end marker and two individual rules obtained by flipping the all-one
entry of projections of widths 5 and 6. Their exact exponents, carries and
rational output numerators and denominators are retained in
`assets/controls.json`, together with the small census's stage counts.

For the marker, one constructed input is
\((2^{16}-169)/27=2421\), with exact image \(21823/3\).
For the altered width-5 rule, one input is
\((2^{96}-216307)/729\), with exact image
\(2200782292062898266487329536/9\). The checker follows each whole constructed
input to its power-of-two endpoint and independently reconstructs its actual
eventual output period.

The signed control is the constant-one rule for \(3x-1\), sending each of
5, 7 and 10 to 1. Projection controls cover the full \(5x+1\) cycle
\(1,3,8,4,2\), and finite 135-step histories from 1, 3, 5, 7, 13 and 27.
The latter histories assert no convergence or divergence.

`util/exact.py` implements the complete rational reconstruction and finite
census. `util/gap.py` implements the boundary controls and inverse-chain
construction. The asset is mathematical input checked by recomputation,
not a success record. A failed obligation produces a nonzero exit even under
optimized Python.
