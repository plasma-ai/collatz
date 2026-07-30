---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence
desc: |
  The route's exact probe: walks the Stern-Brocot spine of log2(3)
  to K <= 200,000 and prints, at each consecutive rung pair, the
  windowed coset minimum's bit size against the conductor's over
  the bit-length + 16 offset window. Exit 0; 43 rungs; minima track
  bits(D) - O(log window) past rung 4.
tags: []
sources: []
created: 2026-07-30T19:16:11Z
updated: 2026-07-30T19:16:11Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/main.py|main.py]]: The 43-rung exact probe (stdlib, deterministic, ~2 min): per
consecutive rung pair (D', D) on the spine, sweeps the
bit-length + 16 offset window of the ⟨2⟩-translate walk
[2^t·(D')^{−1}]_D (both signs), takes the minimum, and prints
rung data with the minimum's bit length and realizing offset.
Exits 0.

***

The run's shape at the extremes: rungs (8,5), (11,7), (19,12) carry
small minima (bits 1, 3, 6 — the finite exceptional prefix, each a
nondegenerate 5-term identity); the largest rungs carry minima within
~20 bits of the conductor (e.g. bits 301,952 at conductor bits
301,971) — the extreme-value tracking bits(D) − O(log window) the
route's candidate theorem predicts. Assertion-hardening (exit-determining
tracking bounds, b > 0 indices, chain-head dedup, per-sign splits) is
audit item 1 on the route page.
