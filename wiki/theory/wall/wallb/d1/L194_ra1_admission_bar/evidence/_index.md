---
name: theory/wall/wallb/d1/L194_ra1_admission_bar/evidence
desc: |
  Machine evidence for L194: the certificate trio, W0 sweep, the
  W1 anchor grid with certified recession, the engineered
  tail-loud face at ~2^181, all four jump families, the ~2^608
  grid-reach pin, the non-(r, E)-factoring witness, the two-route
  420-window R_M gate, and the (4, 60) class-exit pair. Exact
  integer arithmetic; quick and full both < 1 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:05:11Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/d1/L194_ra1_admission_bar/evidence

[[theory/wall/wallb/d1/L194_ra1_admission_bar/_index|..]]

[[theory/wall/wallb/d1/L194_ra1_admission_bar/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/d1/L194_ra1_admission_bar/evidence/main.py` (full, < 1 s) or
`uv run --no-sync python wiki/theory/wall/wallb/d1/L194_ra1_admission_bar/evidence/main.py --quick`
(< 1 s); exit 0 = green, 17 checks. Full mode widens the W0 sweep
and the anchor grid; both modes carry every witness the statement
names. Every verdict path is an integer power comparison — response
signs are decided by x_K^24 2^(5 Delta D3) against x_0^24, never by
floats; the D3 evaluator stops under the certified majorant
(3^19 < 2^31 slope) and fails loud at its cap rather than returning
a capped value. The 420-window mechanical gate is self-contained:
two independently derived exact verdict routes for R_M replace the
original black-box checker import, verdict-for-verdict.
