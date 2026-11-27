---
name: theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction
desc: "Five smooth affine charts literalize B and C separately; each fails every positive A-run followed by either return at unchanged counts."
tags: []
sources: []
id: L10624
statement: |
  Set A(Y)=(531441Y+607537)/131072, B(Y)=(59049Y+70025)/65536
  and C(Y)=(243Y+83)/1024. Write L_w(z)=(3^len(w)z+C(w))/2^sum(w)
  for positive exponent words w and their usual unit-forcing carry C(w).
  The nonconstant affine charts T(Y)=uY+t with u,t in Z[1/6] for which
  T o B=L_v o T for some word v of counts (10,16) and T o C=L_w o T
  for some word w of counts (5,10) are exactly the five coefficient pairs
  (7/4,3/4), (21/8,13/8), (49/16,33/16), (337/48,97/48), (63/16,47/16).
  For each such T, every n>=1 and E equal to B or C, there is no positive
  exponent word z of counts (12n+10,17n+16), respectively (12n+5,17n+10),
  satisfying T o E o A^n=L_z o T.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction/_proof|_proof]]: Complete five-chart classification followed by real and 2-adic control of negative fixed points for every longer packet.

***

The [proof](_proof.md) combines a complete finite classification with a
short exact escape prefix for each chart and an all-length argument.
It includes both signs of both coefficients; the five surviving
charts happen to have positive coefficients.

This is an obstruction to a specified common-boundary construction.
It does not forbid source-dependent odd normalizers, several charts,
different target counts or changed packet boundaries. In particular,
[[theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_index|the buffered descent groups CB and supplies a mixed class outside these hypotheses]].
There is no claim that an ordinary source, or higher-support descent,
is impossible in general.

**Standing.** Author-recorded tier 0; no independent promotion.
[[research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/_index|The evidence regenerates the entire classification and checks each escape prefix, threshold and finite exception]].
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/main.py`.

## Roadmap

The stated class obstruction is complete. The linked packet construction
provides a successful repair, whose general source coverage remains open.
