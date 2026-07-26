---
name: wall/value_floors/L317_band_window_floor/evidence
desc: |
  Machine evidence for L317: Lemma W2 and its twin failure on
  word-complete cells (446 members), the complete per-width
  populations 1, 2, 5, 13, 28 with band-exit certificates, the
  floor and caps on every in-band member, the B = 1 sharpness walk,
  the diagonal full-premium violations, and the attainment-dodge
  arithmetic. Quick ~1 s, full ~1 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:36:47Z
updated: 2026-07-23T22:36:47Z
---

# wall/value_floors/L317_band_window_floor/evidence

[[wall/value_floors/L317_band_window_floor/_index|..]]

[[wall/value_floors/L317_band_window_floor/evidence/main.py|main.py]]:
Exact-integer verification of Lemma W2 on the word-complete cells, the
complete per-width band populations with their floors and caps, B = 1
sharpness, the twin diagonal's full-premium miss, and the attainment
dodge.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~1 s, full ~1 s) checks, in order: Lemma W2 on the
word-complete +1 INTO-1 cells (r <= 5, E <= 22; quick r <= 4,
E <= 16) — the cap 3^r(v_0+1) <= 2^E + 2^r and the nonemptiness
bound, with the minus diagonal violating both displays at every r
in range; the complete per-width populations by exhaustion over
v_0 + 1 <= 2^B with a band-exit certificate per root (counts 1, 2,
5, 13, 28 at B = 1..5), verifying on every in-band member the band
floor, the root cap, the germ cap d <= B, and the finer L316 floor
at the member's own germ; sharpness at B = 1 (the root chain
attains the floor exactly); the twin failure (the 3n-1 diagonal is
in-band at every width and misses the floor by the full premium);
and the attainment-dodge arithmetic (minimal E with
2^E == bar_3(r) mod 3^r is exactly r + 3^(r-1), out-running every
band 2^B 3^r).
