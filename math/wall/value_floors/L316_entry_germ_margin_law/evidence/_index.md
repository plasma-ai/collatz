---
name: wall/value_floors/L316_entry_germ_margin_law/evidence
desc: |
  Machine evidence for L316: the exhaustive 147,456-chain census
  with the any-root identity and a perturbed-floor control, the
  spectrum-gap arithmetic, the scoped attainer construction at all
  30 cells with truncation and spacing checks, the sub-threshold
  family structure, the bar-rider and funded-arrival families, and
  the corner values. Quick ~1 s, full ~1 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:32:13Z
updated: 2026-07-23T22:32:13Z
---

# wall/value_floors/L316_entry_germ_margin_law/evidence

[[wall/value_floors/L316_entry_germ_margin_law/_index|..]]

[[wall/value_floors/L316_entry_germ_margin_law/evidence/main.py|main.py]]: Exact
integer census of the margin law, first-slack law, and any-root
identity over all odd v_0 < 2^14, r = 2..10, both signs (147,456
prefix-chains), with a perturbed-floor negative control, the
spectrum-gap arithmetic to r = 64, scoped attainment at all 30
cells with truncation and class-spacing checks, the sub-threshold
family structure, the bar-rider and funded-arrival families, and
the corner values by word-complete cell enumeration. Quick ~1 s,
full ~5 s.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~1 s, full ~5 s) checks, in order: the exhaustive census
(all odd v_0 < 2^14, r = 2..10, both signs — 147,456 prefix-chains;
quick v_0 < 2^11, r = 2..8) of the margin law, the first-slack law,
and the any-root identity; a negative control (a perturbed floor at
premium + 1 is refuted by the tight corner 113); the spectrum-gap
arithmetic (2^d bar_3(r-d) strictly decreasing in d, minimum
2^(r-1), r <= 64); scoped attainment at all 30 (c, r <= 6, d) cells
with the order computation ord(2 mod 3^r) = 2*3^(r-1), forward
verification of the first inhabited class solutions, and the
truncation and class-spacing checks; the truncation probes on both
signs including the two edge instances; the bar-rider family
2^m - 1 to m = 40 plus m = 180; the funded-arrival family 8t + 3 at
germ exactly 2; and the corner values mu(2,4), mu(2,10), mu(3,10)
by word-complete cell enumeration with the tight corner
113 -> 85 -> 1 walked explicitly.
