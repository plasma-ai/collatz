---
name: wall/wallb/d1/L299_m3_ramp/evidence
desc: |
  Machine evidence for L299:
  DP vs brute vs closed form for the M = 3 ramp maximum
  O_max(N) = floor((3N - 6)/4) with the exceptional cell at
  N = 3, the full-mode head ledger (58,611 words at m <= 17), the extremal
  word at every truncation, falsifier controls, and a fresh
  in-vivo battery (10 segments, 4 at the exceptional N = 3).
  Exact integers in every verdict path. Quick 0.13 s, full 0.9 s,
  exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:33:10Z
updated: 2026-07-24T01:33:10Z
---

# wall/wallb/d1/L299_m3_ramp/evidence

[[wall/wallb/d1/L299_m3_ramp/_index|..]]

[[wall/wallb/d1/L299_m3_ramp/evidence/main.py|main.py]]: Exact-integer
verifier: the DP closed form O_max(N) = floor((3N - 6)/4) with the exceptional
cell O_max(3) = 1, exhaustively for N = 2..240, brute force == DP at N <= 19,
the extremal word attaining O_max at every N, the deficit table d(N), the
head-ledger conservation identity 4O = 3m - 3U - S on all 58,611 legal words
at m <= 17 with the two tight-equality mechanisms, falsifier controls, and an
in vivo calibration battery with pinned counts. ~0.2 s quick, ~1 s full.

***

The suite runs green in both modes (7 checks). The DP maximum
over the M = 3 constraint set (offset-1 point even, maximal
1-runs of length L <= 3, a run entering at offset k has
3L <= 2k) equals the closed form at every N = 2..240 (quick
N <= 60); an independently encoded brute force confirms the DP
at N = 2..19; the head-ledger identity and both equality
mechanisms are verified on every legal word to the enumeration
cap (58,611 words at m <= 17 in full mode); the extremal word
0 1 0 1 1 0 (1110)^omega truncated to m = N - 1 is legal and
attains the maximum at every N; falsifier controls and the
pinned in-vivo battery close the loop. Runtimes: quick 0.17 s,
full 1.3 s.
