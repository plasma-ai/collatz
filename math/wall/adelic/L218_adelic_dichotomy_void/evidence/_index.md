---
name: wall/adelic/L218_adelic_dichotomy_void/evidence
desc: |
  Machine evidence for L218: the exhaustive both-twins census
  (dichotomy, both local congruences, all three void inequalities,
  per-hit orbit closure, the exact 37-point catalogue at K <= 10),
  the adelic ledger balance of every realized cycle class, the
  void-width witnesses at (2,4) and (8,13), the LTE ruler, the A3
  word-repulsion leg on the 17-class, the (7,11) worked void
  example, and seeded random large-cell spot checks. Quick ~0.3 s,
  full ~16 s (the K <= 10 census).
tags: []
sources: []
created: 2026-07-23T22:00:47Z
updated: 2026-07-23T22:00:47Z
---

# wall/adelic/L218_adelic_dichotomy_void/evidence

[[wall/adelic/L218_adelic_dichotomy_void/_index|..]]

[[wall/adelic/L218_adelic_dichotomy_void/evidence/main.py|main.py]]: Exhaustive
exact-arithmetic census of every pointed word at K <= 8 (quick) /
K <= 10 (full: 478,191 words, 75 cells) checking the dichotomy,
both local congruences, the void, per-hit orbit closure, and the
exact 37-point catalogue; plus the adelic ledger balance of every
realized cycle class, the void-width witnesses at (2,4) and (8,13),
the LTE ruler, A3 word repulsion on the 17-class, the (7,11) worked
void example, and seeded random cells with K up to 20000.

***

Run `python3 main.py --quick` (~0.3 s) or `python3 main.py` (~16 s;
the full K <= 10 census). Exit 0 = green; exact integer/Fraction
arithmetic throughout, no floats.
