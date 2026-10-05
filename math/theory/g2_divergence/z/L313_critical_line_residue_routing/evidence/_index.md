---
name: theory/g2_divergence/z/L313_critical_line_residue_routing/evidence
desc: |
  Machine evidence for L313: the straddle, wall, collar, and margin
  certificates (E-block), the mechanical-word bracket to horizon
  with flip controls (W-block), the five not-capped exhibit rows
  with exact integer slacks plus the supercritical control
  (N-block), the per-scale kill-cell replay with no-kill control
  (Z-block), the run-length = entry-depth join (R-block), and the
  folded schedule facts at (17, 27) and (19, 30) (F-block). Exact
  integers; no floats; ~1 s in both modes.
tags: []
sources: []
created: 2026-07-24T01:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/z/L313_critical_line_residue_routing/evidence

[[theory/g2_divergence/z/L313_critical_line_residue_routing/_index|..]]

[[theory/g2_divergence/z/L313_critical_line_residue_routing/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/z/L313_critical_line_residue_routing/evidence/verify/_index|verify/]]: Second-route check for L313 from the fresh-context adversarial
round: an independent e-oracle recomputes e(m*) for all five
N-rows; all 27 rotation constants of the (17,27) floor word
recomputed by affine-map composition -- no residue 0 mod 5077565,
minimum distance 121789 re-derived; the rung profile rebuilt as a
Christoffel word reproducing the min-phase defect pin = 3; and the
firing-phase analysis (the b0 = 60 kill fires exactly at the
min-defect phase 0). Exit 0 = all attacks survived.

***

`main.py` verifies every certificate, exhibit, and folded schedule
fact of the claim in exact integer arithmetic; `--quick` differs
from full mode only in scan horizons (word bracket and control-cap
scans). Exit 0 = green. Negative controls are built in per block
(boundary bases, flipped letters, planted violators, wrong rungs).
