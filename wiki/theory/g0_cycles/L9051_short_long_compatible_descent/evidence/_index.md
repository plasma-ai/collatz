---
name: theory/g0_cycles/L9051_short_long_compatible_descent/evidence
desc: "Exact core coefficients, closed state paths, complete gcds, primitive ranks, and native controls."
tags: []
sources: []
created: 2026-10-28T09:15:13Z
updated: 2026-10-28T09:26:42Z
---

# theory/g0_cycles/L9051_short_long_compatible_descent/evidence

[[theory/g0_cycles/L9051_short_long_compatible_descent/_index|..]]

[[theory/g0_cycles/L9051_short_long_compatible_descent/evidence/main.py|main.py]]: ...

***

`main.py` checks all eleven finite edges and both coefficients of the
infinite core identity with exact integers and fractions. It tests every
closed path on run lists of lengths one through three over
{1,2,3,4,5,21,22,30}, additional longer mixtures and a long-run example.
All positive-conductor examples retain the full gcd, every rotation,
double and triple presentations, and the original primitive rank. A
direct virtual-trajectory replay checks the fixed-map r=4 count failure.
Native signed and multiplier-five cycles, and the excluded word 22,
remain controls. The unbounded statement is proved by the symbolic edge
identities, not by extrapolating this grid.

The program uses Python integers, fractions and the shared Checker,
runs in a few seconds including under `python -O`, and writes no files.
