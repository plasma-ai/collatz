---
name: g2_divergence/div/L326_mod3_sieved_packing_cap/evidence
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
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L326_mod3_sieved_packing_cap/evidence

[[g2_divergence/div/L326_mod3_sieved_packing_cap/_index|..]]

[[g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/main.py|main.py]]:
Exact-integer/Fraction verification of the scale closed forms, the e-bracket
certification inventory (upper and lower), the global ninth-power cap on the
extremal packing checked against the certified LOWER e-bracket, the peak-law
count bound, the extremal minima with the 1687/1000 dividend cap, the sieved
window form, and the in-vivo climb prefix of 26623. `--quick` ~0.2 s, full ~1 s
(the 10^5-term scale sweep).

[[g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify/_index|verify/]]:
Second-route check for L326 from the fresh-context adversarial
round: fresh greedy recomputation of every extremal packing
minimum (1266/2571, 6247/18775, 6676, the 1687/1000 dividend),
the global and window ninth-power caps verified against certified
LOWER e-brackets (closing the upper-bracket slack), and a
real-orbit hunt -- 14,681 maximal all->=41 windows over odd seeds
< 60000 all obey the window cap. Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both modes
cover every check.
