---
name: research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements
desc: |
  Doors (n2a)/(n2b): finer occupation bookkeeping -- per-cell
  sharpening of the anti-collision counts, and the kappa mod-3 edge
  refinement (exact CRT, shrinks transition counts ~3x, can never
  empty an edge). Walled: both leave enormous slack at the surviving
  ghost, and both are occupation-representation rows subject to the
  realization argument.
tags: []
sources: []
status: walled
created: 2026-07-23T22:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/_index|..]]

***

Two DISTINCT refinement mechanisms of the
[row form](../../../../../../theory/g2_divergence/div/L271_taut_crash_absorption/row_form.md)'s occupation bookkeeping, recorded
separately because conflating them was a repaired defect of the
original record:

- **(n2a) per-cell anti-collision sharpening.** The assembled R7
  rows aggregate the distinctness counts per climb length K; the
  sharpening states them per cell. Exact margins at the surviving
  ghost's cell are enormous (the cell's member count over a window
  dwarfs w -- the aggregated K = 1 row would already carry slack of
  order 2^27 at w = 16), so the sharpened row cannot bind there
  either.
- **(n2b) kappa mod-3 edge refinement.** L271 (i) pins the crash
  image's class kappa_D mod 6; the assembled transition masks
  deliberately dropped the mod-3 half (a sound relaxation).
  Restoring it by exact CRT shrinks transition-class counts by a
  factor ~3 (at the ghost's transition the refined class 19 mod 24
  still holds 178,956,971 members) and -- because the moduli are
  coprime -- can NEVER empty an edge: the refinement thins masks, it
  cannot kill one.

**Why this is walled.** Both mechanisms leave the surviving ghost's pricing
untouched by exact computation, and both are pure occupation rows: the
realization argument recorded on the
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows/_index|run-cap
door]] applies verbatim (real convergent segments realize the same occupation
data, so such rows can never produce c = +1 infeasibility). The value that
remains is bookkeeping precision for any successor assembly, at no soundness
risk.
