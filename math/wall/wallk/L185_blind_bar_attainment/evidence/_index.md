---
name: wall/wallk/L185_blind_bar_attainment/evidence
desc: |
  Machine evidence for L185: LTE exactness at r = 1..6, the witness
  family replayed through the 2^249-scale r = 6 witness (bar and
  margin identity exact), the known minima 1, 3, 151, 26512143, the
  r = 4 chain peak above 10^7, an exhaustive both-sign INTO-1 census
  for the bar and its equality case, two distinct-E bar-attaining
  chains at fixed r, the (2, 10) obstruction with its class minima,
  the q = 9 and q = 17 instances, and the c = -1 all-ones loop.
tags: []
sources: []
created: 2026-07-23T20:54:36Z
updated: 2026-07-23T20:54:36Z
---

# wall/wallk/L185_blind_bar_attainment/evidence

[[wall/wallk/L185_blind_bar_attainment/_index|..]]

[[wall/wallk/L185_blind_bar_attainment/evidence/main.py|main.py]]:
Exact-integer replay of the LTE identity nu_3(2^(3^(r-1)) + 1) = r and the c =
+1 witness family at r = 1..6 (r = 6 at the 2^249 scale; `--quick` stops at 5)
with words, rho = 3^r - 2^r, and the margin identities; the known minima at r =
1..4; the capped INTO-1 census with equality iff an all-ones prefix; unbounded
E at fixed r; the (2, 10) obstruction; and the general-q instances at q = 9 and
17. `--quick` ~0.1 s, full ~0.4 s.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s, 25 checks; full
~0.4 s, 27 checks) checks, in order: LTE exactness
nu_3(2^(3^(r-1)) + 1) = r for r = 1..6; the witness family replay at
c = +1 -- for each r the formula v_0 = 2^r (t+1) - 1 with
t + 1 = (2^(3^(r-1)) + 1)/3^r realizes the word (1, ..., 1, 2j),
lands at 1, attains rho = 3^r - 2^r exactly, and satisfies the
margin identity (full replays r = 1..6, where the r = 6 witness
lives at the 2^249 scale; `--quick` stops at r = 5); the known
minima v_0 = 1, 3, 151, 26512143 at r = 1..4; the r = 4 chain values
26512143 -> 39768215 -> 59652323 -> 89478485 -> 1 peaking above
10^7; an exhaustive both-sign INTO-1 census under caps
(r, E) = (4, 16) full, (3, 12) quick -- every chain respects the bar
with equality iff all-ones prefix, and every chain satisfies its
margin identity; two bar-attaining chains with distinct E at r = 2
and r = 3 (the next exponent in the completion progression); the
(2, 10) obstruction (1019 == 2 mod 9) with realized class minima
mu_+ = 7 (v_0 = 113, word (2, 8)) and mu_- = 11 (v_0 = 115, word
(3, 7)); the general-q instances q = 9, r = 2 (v_0 = 101, word
(1, 12), rho = 11) and q = 17, r = 2 (v_0 = 29722957, E = 33,
rho = 19); and the c = -1 all-ones loop at 1 giving g(r; -1) = 0 for
r = 1..6.
