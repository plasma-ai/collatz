---
name: wall/foundations/L45_depth2_reentry_forcing/evidence
desc: |
  Machine evidence for L45: the drop identity exhaustively over odd
  n plus structured large instances, the halving-budget identity
  and inequality at every cut with the sharp -2 slack, the
  (10100)^inf witness package (the -5 cycle, the n = 27 shadow, the
  prefix-count formula), the integer certificates with the
  log2(4/3) five-digit bracket, and the negation-conjugacy
  transfer.
tags: []
sources: []
created: 2026-07-23T20:38:57Z
updated: 2026-07-23T20:38:57Z
---

# wall/foundations/L45_depth2_reentry_forcing/evidence

[[wall/foundations/L45_depth2_reentry_forcing/_index|..]]

[[wall/foundations/L45_depth2_reentry_forcing/evidence/main.py|main.py]]:
Exact-integer verification of the drop identity exhaustively over odd n plus
structured 2^tau m - 1 instances, the halving-budget identity and inequality at
every cut of exhaustive, Mersenne, power-of-two, path-record, and 128-bit
starters (the -2 slack attaining 0), the -5 cycle witness package with its
positive shadow 27, the window certificates including the five-digit log2(4/3)
bracket, and the negation conjugacy branch by branch. `--quick` ~0.3 s, full
~1.7 s.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.3 s, full ~1.7 s) checks, in order: the drop identity
of (i) exhaustively over odd n < 2^21 (quick 2^18) plus 448
structured instances n = 2^tau m - 1 with tau <= 64 and large odd
m; the halving-budget identity of (ii) and the inequality
e_K >= 2 O_K - O_K^{t>=2} - 2 at EVERY cut of ~10^4 exhaustive
starters (quick 2000) plus Mersenne numbers, powers of two (cuts
inside the initial even run, exercising the cut-relative I_K), the
six path records, and deterministic 128-bit starters, with the
minimum slack confirmed to be 0 (the -2 is not improvable); the
witness package of (iv) — the exact -5 cycle under the
residue-branch formula (word 10100, odd t-values {2, 1},
v-alternation {1, 2}), the positive shadow 27 = -5 mod 32
following one full period to 31, and the prefix odd-count formula
2m + [r >= 1] + [r >= 3] at every length to 800; the integer
certificates 36 > 32, 4 < 5, 9 >= 8, the rational comparison
template at 415/1000 and 416/1000, and the bracket log2(4/3) in
(0.41503, 0.41504) via 2^158497 > 3^100000 > 2^158496; and the
negation conjugacy of (v) — -C(x) = C^-(-x) on |x| <= 10^4 (quick
2000), the (v,t) transfer identities on odd x, and the witness
mapping to the positive 3n-1 cycle through 5. The liminf statement
(iii) quantifies over divergent orbits and has no computational
instances; the checks pin the two exact identities and every
constant the proof combines.
