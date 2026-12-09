---
name: theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence
desc: |
  Machine evidence for L232: the pin's certified enclosures (Lambda(q')
  > 0, the F1 slack 7.200e-23 <= 2^-73, the pin 7.700928e41 and floor
  H_min > 7.70092775e41 (rounded down) > 2^139.14, the 65-bit spread
  against the
  window end), and the twin gate on exact rationals (17-cycle harmonic
  mean 35.75, mirrored ledger identity 2^11/3^7 zero-width, mirrored
  enclosure admits; Lemma 1/1' identities on the trivial and all three
  twin cycles).
tags: []
sources: []
created: 2026-07-23T17:45:00Z
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence

[[theory/g0_cycles/L232_corner_harmonic_mean_pin/_index|..]]

[[theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence/main.py` (BITS = 500), then add `--bits 700` for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle. The twin
cycles are walked from their seeds, not hardcoded, so the zero-width
ledger identities certify real orbits.
