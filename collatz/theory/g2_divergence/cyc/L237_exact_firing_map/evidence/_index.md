---
name: theory/g2_divergence/cyc/L237_exact_firing_map/evidence
desc: |
  Machine evidence for L237: certified CF of delta from fresh series
  enclosures with the rung-coincidence and semiconvergent anchors,
  the closed-form firing table recomputed and checked against the
  pinned 50-row integers, the both-sides battery by direct mechanism
  evaluation, the X_0 fire set {91, 92}, and the X* cascade fire set
  {91..97} with exact stop ratios.
tags: []
sources: []
created: 2026-07-23T22:56:02Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/cyc/L237_exact_firing_map/evidence

[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|..]]

[[theory/g2_divergence/cyc/L237_exact_firing_map/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/cyc/L237_exact_firing_map/evidence/verify/_index|verify/]]: Second-route check for L237 from the fresh-context adversarial
round (own log series, own CF, own mechanism): the entire 50-row
firing table (n_req + X_fire) recomputed independently with an
own-both-sides battery per row, an untested-region extension to
m = 141..160 confirming the structure is no tabulation artifact,
the plateau increment law verified exactly, n_req(91) = 36
certified both sides, and X_fire(92) bracketed in (2^69, 2^70).
Exit 0 = all attacks survived.

***

One harness: `main.py` re-derives the firing table from a fresh
certified continued fraction and runs the both-sides battery on two
independent code paths (~0.25 s --quick, ~2.5 s full; exit 0 =
green).
