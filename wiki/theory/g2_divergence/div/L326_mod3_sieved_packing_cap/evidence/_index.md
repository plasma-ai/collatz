---
name: theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence
desc: |
  Machine evidence for L326: exact rational certification of every
  displayed constant (e-bracket, cube and 40th-power comparisons,
  the alternating-series ln(10/9) bound), the 9th-power cap forms
  on the extremal packings, the peak-law count bound, the exact
  extremal minima (1266/6247/6676/2571/18775), the 1266-value
  dividend cap, and the in-vivo 26623 climb check (can-fail leg).
  Exact integer/Fraction arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:14:52Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|..]]

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify/_index|verify/]]: Second-route check for L326 from the fresh-context adversarial
round: fresh greedy recomputation of every extremal packing
minimum (1266/2571, 6247/18775, 6676, the 1687/1000 dividend),
the global and window ninth-power caps verified against certified
LOWER e-brackets (closing the upper-bracket slack), and a
real-orbit hunt -- 14,681 maximal all->=41 windows over odd seeds
< 60000 all obey the window cap. Exit 0 = all attacks survived.

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/main.py` (or `--quick`); both modes
cover every check.
