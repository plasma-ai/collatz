---
name: wall/smooth_flow/L171_connection_cocycle_nonconstant/evidence
desc: |
  Machine evidence for L171: the integer-agreement identity f_C = T
  on Z, the certified preconditions (inf f_C' >= 0.303, the
  three-zone f_C > id certificate), the end-segment tail constants,
  the clock enclosures at the three exact dyadic pins with the
  functional-equation smokes, and the frozen floor / dip-chain /
  both-signs comparisons as exact-rational endpoint checks.
tags: []
sources: []
created: 2026-07-23T22:07:41Z
updated: 2026-07-25T00:56:51Z
---

# wall/smooth_flow/L171_connection_cocycle_nonconstant/evidence

[[wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|..]]

[[wall/smooth_flow/L171_connection_cocycle_nonconstant/evidence/main.py|main.py]]: Certified
interval-arithmetic verifier (exit 0 = green; ~20 s quick, ~80 s
full at raised precision): the exact identity f_C = T on the
integers, the preconditions (inf f_C' >= 0.303, the three-zone
f_C > id certificate), the end-segment tail constants, the Koenigs
clock enclosures at the three dyadic pins with verified
interval-Newton pullbacks and functional-equation smokes, and the
frozen osc-floor / dip-chain / both-signs constants re-proven by
exact Fraction comparison of enclosure endpoints.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit
0 = green; `--quick` ~20 s, full ~1.5 min) checks, in order: the
exact rational identity f_C(n) = T(n) against tools.collatz_t and
the parity formula; the certified end-segment constants (M2, RHO,
Q_LO; M2G, GP_END) with RHO < 1 and GP_END > 1; the middle-zone
f_C > id lower bound and inf f_C' >= 0.303 on [-1, 0] (subdivided
mean-value evaluation); the f_C'' symmetry smoke; the certified
E-enclosures at the pins -1/2, X_HI = -8451/32768,
X_LO = -201409/524288 (telescoped-Koenigs evaluators, verified
interval-Newton pullback, explicit tails); both clock functional
equations and E-invariance as enclosure overlaps; and the
statement's frozen quotables (osc floor, dip-chain margins,
both-signs values) as exact Fraction comparisons of enclosure
endpoints. Full mode re-proves everything at raised precision (320
bits, stop radius 2^-96). The support library
`util/interval.py` is the dyadic-Fraction interval layer with the
certified pi / sin / cos / log enclosures.
