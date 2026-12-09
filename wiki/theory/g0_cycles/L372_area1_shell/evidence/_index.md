---
name: theory/g0_cycles/L372_area1_shell/evidence
desc: |
  Machine evidence for L372, exact arithmetic throughout: the
  certified convergent table with sign alternation, the exact
  Wronskian ladder, exhaustive shell scans at j <= 8 (superset,
  zero hits), certified reduced sweeps at j = 9..13, subgroup
  certificates at levels 13/15/18/19 with enclosure-certified
  conductor signs, the Cond+ table and both EIM closure chains,
  the overshoot theorems' machine legs (U/K/S/CG/M), the
  saturation-law instance, and the fence-cell prime at D_43.
tags: []
sources: []
created: 2026-07-23T19:30:28Z
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L372_area1_shell/evidence

[[theory/g0_cycles/L372_area1_shell/_index|..]]

[[theory/g0_cycles/L372_area1_shell/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L372_area1_shell/evidence/main.py --quick` for the fast pass (87 checks, ~2 s) or `uv run --no-sync python wiki/theory/g0_cycles/L372_area1_shell/evidence/main.py` for the full run (the exhaustive j = 8 shell scan,
direct big-modulus sweeps at j = 9..11, the cross-level gcd table to
j = 16, Theorem U's census to k = 140, and Theorem K's counts to CF
depth 2997). Exact integer and Fraction arithmetic throughout; the
conductor signs at the deep certificate levels and the ln 3 threshold
are certified by exact rational log enclosures. util/necklace.py
holds the claim-local helpers (words, rho ladder, subgroup closures,
enclosures).
