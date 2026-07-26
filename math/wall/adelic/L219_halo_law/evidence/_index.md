---
name: wall/adelic/L219_halo_law/evidence
desc: |
  Machine evidence for L219: Theorem H exhaustive (both twins, all
  words A <= 8, all |y| <= 40, infinite case by exact vanishing),
  Lemma R bijectivity to A = 12 with prefix realization, Lemma F
  rotation identity and 2-adic itineraries, the window-distance
  formula vs direct maxima, the depth-blindness witness packages at
  s = 7..12, and the wild-prime O2 sweep (all 15 wild p <= 59
  witnessed). Quick ~0.1 s, full ~0.3 s.
tags: []
sources: []
created: 2026-07-23T22:25:32Z
updated: 2026-07-23T22:25:32Z
---

# wall/adelic/L219_halo_law/evidence

[[wall/adelic/L219_halo_law/_index|..]]

[[wall/adelic/L219_halo_law/evidence/main.py|main.py]]: Exact-integer
verifier (exit 0 = green, ~0.3 s full): Theorem H exhaustively (the halo
valuation equals the itinerary agreement length; both twins, words to
A = 8, |y| <= 40), the Lemma R residue bijection onto Z/2^A, Lemma F's
rotation identity and fixed-point itineraries, the window-distance
formula against direct window maxima, the Proposition O equal-halo
opposite-truth witnesses, and the O2 wild-prime sweep to p <= 59.

***

***

Run `python3 main.py` (full) or `python3 main.py --quick`. Exact
integer arithmetic only; deterministic; exit 0 = green. Measured
runtimes: ~0.1 s quick, ~0.3 s full.
