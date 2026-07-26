---
name: g2_divergence/cyc/L237_exact_firing_map/evidence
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
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/cyc/L237_exact_firing_map/evidence

[[g2_divergence/cyc/L237_exact_firing_map/_index|..]]

[[g2_divergence/cyc/L237_exact_firing_map/evidence/main.py|main.py]]:
Exact verifier (int/Fraction decides everything, exit 0 = green,
~2.5 s full / ~0.25 s --quick): a fresh certified continued fraction
of delta = log2 3 with the rung-coincidence and semiconvergent
anchors, the closed-form X_fire table recomputed and pinned against
all 50 rows, the both-sides battery (Fire true at X_fire, false at
X_fire - 1) on an independent direct code path, the X_0 = 2^71 - 1
endpoints with fire set exactly {91, 92}, and the X* cascade fire set
{91..97} with exact stop and first-rung ratios.

[[g2_divergence/cyc/L237_exact_firing_map/evidence/verify/_index|verify/]]:
Second-route check for L237 from the fresh-context adversarial round (own log
series, own CF, own mechanism): the entire 50-row firing table (n_req + X_fire)
recomputed independently with an own-both-sides battery per row, an
untested-region extension to m = 141..160 confirming the structure is no
tabulation artifact, the plateau increment law verified exactly, n_req(91) = 36
certified both sides, and X_fire(92) bracketed in (2^69, 2^70). Exit 0 = all
attacks survived.

***

One harness: `main.py` re-derives the firing table from a fresh
certified continued fraction and runs the both-sides battery on two
independent code paths (~0.25 s --quick, ~2.5 s full; exit 0 =
green).
