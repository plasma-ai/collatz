---
name: wall/foundations/L290_mahler_windows_level_blind/evidence
desc: |
  Machine evidence for L290: the exact window certificates, the
  Terras bijection exhaustively to level 8, the one-class
  dictionary brute-forced over all realized itinerary words of
  length 10 mod 2^16, the psi prefix words, the dilution
  arithmetic behind L0 = 100m + 240, the periodic-tail and
  convergent-tail frequency legs, Y-invariance, and the -7-cycle
  witness data.
tags: []
sources: []
created: 2026-07-23T21:21:17Z
updated: 2026-07-23T21:21:17Z
---

# wall/foundations/L290_mahler_windows_level_blind/evidence

[[wall/foundations/L290_mahler_windows_level_blind/_index|..]]

[[wall/foundations/L290_mahler_windows_level_blind/evidence/main.py|main.py]]: Exact
window certificates (6^39 > 2^100 and companions, with the window
ordering as exact rationals), the Terras bijection exhaustively to
level 8, the one-class dictionary brute-forced over all realized
itinerary words of length 10 mod 2^16, the psi prefix words, the
dilution arithmetic and patched-sequence frequencies behind the
pair construction, the convergent-tail exclusion, Y-invariance,
and the -7 cycle witness. Quick ~0.2 s, full ~0.25 s.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; `--quick` ~0.2 s, full ~0.25 s) checks, in order: the
certificates 6^39 > 2^100, 2^3 > 6, 2^5 < 6^2, 2^60 > 6^23 and the
window ordering as exact rationals; the Terras level-m bijection
exhaustively for m <= 8 (quick: 6); the one-class dictionary leg --
every realized C-itinerary word of length 10 cuts exactly one
residue class mod 2^(z + e), brute force over all of Z/2^16 (quick:
length 8 mod 2^12); the psi-recoded prefix words (golden-mean,
|w_r| = m + ones <= 2m, and cylinder = r mod 2^m for m <= 4); the
periodic-tail window frequencies and the two dilution inequalities
at L0 = 100m + 240 for m <= 8; the patched sequences w_r 0
(10010)^inf staying in-window; the convergent-tail exclusion
instance (every length-53 window of (100)^inf below 39/100); the
Y-invariance leg; and the -7 cycle (closure, itinerary, odd-mass
2/5, empty positive trace).
