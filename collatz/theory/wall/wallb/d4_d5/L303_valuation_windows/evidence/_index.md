---
name: theory/wall/wallb/d4_d5/L303_valuation_windows/evidence
desc: |
  Machine evidence for L303: window calculus at members ~2^186, the
  LTE identity at all 11 valid pairs, the exact 33-row K_0 table,
  the pairing kill on the FULL 18-config grid with m = 1
  attainment, the census DP with the committed depth-44 total
  703693093818, the climb witnesses, and the sigma mirror.
tags: []
sources: []
created: 2026-07-24T03:28:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L303_valuation_windows/evidence

[[theory/wall/wallb/d4_d5/L303_valuation_windows/_index|..]]

[[theory/wall/wallb/d4_d5/L303_valuation_windows/evidence/main.py|main.py]]: ...

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; `--quick` ~0.2 s, full ~0.5 s) checks, in order: the
vendored window calculus -- bijection, window identity at members
~2^186, jump words -- for all six (q, c); the anchor closed form
(q - 2) c_w(1^m) = q^m - 2^m and the LTE identity against direct
big-integer valuations at the 11 valid pairs (m <= 300 full, 100
quick); the exact K_0 table (33 rows, induction-certified tails,
K_0(5, 3, 1/4) = 5 pinned); the pairing kill -- count <= 2^(m-1),
the pair fact, and m = 1 attainment -- on the FULL 18-config grid
(p, q, c) in {5, 7, 11} x {3, 5, 9} x {+-1} (m <= 12 full, 9
quick), the row's coverage contract enforced directly; the census
DP at the committed (p, j) configs, tied to brute-force enumeration
at m <= 10, bounded by the pairing count at every depth, with the
committed depth-44 zero-column total 703693093818 at (5, 2), q = 3
in full mode; the flagship witness 110011 (c_w = 125 = 5^3, class
19 mod 64, exact one-window increase) with its twin mirror and the
q = 5 witness 11011011 at (7, 2); and the sigma leg
(c_w^(q,-1) = -c_w^(q,+1) exhaustively, census state mirror
r -> -r). K_0 and census tables are written to
`output/valwin_tables.md` (courtesy snapshot, zero evidentiary
weight).
