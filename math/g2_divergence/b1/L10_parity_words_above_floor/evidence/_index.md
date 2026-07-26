---
name: g2_divergence/b1/L10_parity_words_above_floor/evidence
desc: |
  Machine evidence for L10: no-11 admissibility on whole orbits, the
  substitution bridge letter-for-letter with the greedy-decode
  bijection on full finite symbol spaces, exhaustive finite-prefix
  realization through the verified Terras bijection, the exact
  drift identity in Q, both caps in product form with the real-W
  Cap-2 falsifier, integer certificates for the window and margin
  arithmetic, and cycle pinning with the 3n-1 reversal.
tags: []
sources: []
created: 2026-07-23T20:17:57Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/b1/L10_parity_words_above_floor/evidence

[[g2_divergence/b1/L10_parity_words_above_floor/_index|..]]

[[g2_divergence/b1/L10_parity_words_above_floor/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.2 s, full ~1 s): exact checks of no-11
admissibility on whole orbits, the substitution bridge letter-for-letter with
the greedy-decode bijection on full finite symbol spaces, exhaustive
finite-prefix realization cross-checked through the Terras bijection, the drift
identity exact in Q, both caps in product form with the real-W falsifier at 17,
the window and margin integer certificates, and cycle pinning with the 3n-1
reversal.

***

`main.py` (exact integer/Fraction arithmetic in every load-bearing
comparison, deterministic, exit 0 = green; `--quick` ~0.2 s, full
~1 s) checks, in order: no factor 11 in the C-word of any n <= N on
whole orbits; the substitution bridge (C-word = image of T-word under
1 -> 10, 0 -> 0) letter-for-letter on 40-T-step prefixes; greedy
decoding inverting the substitution on EVERY no-11 word of length
<= L, with (a')'s t formula; (a')'s realization exhaustively -- the
Terras bijection verified on all residues per width, each admissible
prefix's class located through it, four members verified by direct
C-orbit computation, and a neighboring class excluded; the drift
identity exact in Q at every step of five whole orbits; Cap 1 and
Cap 2 in exact product form on the orbit of 27; the real-W falsifier
(the single value 17 above W = 33/2 violates Cap 2's display since
1/51 > 2/105, while integer W = 16 restores it with equality of the
packing term); the margin certificates 2^3 > 6 and 2^3 < 10; e < 3 by
exact series with tail bound (certifying the 2^{-70} pinning width at
W = 2^68); the trivial-cycle identity 2^2 = 3 * (1 + 1/3); and the
3n-1 reversal on the cycles through 1, 5, and 17 (exact identity with
(1 - 1/(3v)) factors, 2^e < 3^a, densities above the edge by the
integer certificate 6^a > 2^p).
