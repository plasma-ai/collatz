---
name: research/g2_divergence/realization/full_window_subtree_l87/doors
desc: |
  Doors on L87: the walled t >= 0 window variant (the contracting
  branch breaks complete enumeration -- a documented verification
  trap) and the open per-h bracket certification (does theta(W_h)
  stay boundedly below 1 as the window deepens?).
tags: []
sources: []
created: 2026-07-23T21:43:19Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/realization/full_window_subtree_l87/doors

[[research/g2_divergence/realization/full_window_subtree_l87/_index|..]]

[[research/g2_divergence/realization/full_window_subtree_l87/doors/higher_h_brackets/_index|higher_h_brackets/]]: Open door: certify exponent brackets theta(W_h) for h >= 2. The
h = 1 scheme -- per-window weighted domination above, max-k
comparison rows below, all in exact rationals -- applies per
fixed h with more node types and wider windows; the interesting
question is whether theta(W_h) stays boundedly below 1 as h
grows, quantifying how much density fixed windows forgo.

[[research/g2_divergence/realization/full_window_subtree_l87/doors/t0_window_variant/_index|t0_window_variant/]]: Walled door: the t >= 0 window variant (keep children
t = 0..3^h - 1). Every eps = 1 node keeps the contracting child
v_0 = (2u - 1)/3 < u, descending chains break complete
enumeration, and the observed near-density exponent of that
variant is an artifact of boundary-truncated counting. A denser
windowed system wanting t = 0 mass must carry the contraction
bookkeeping as first-class state.

***

Two doors: one walled variant that documents why the kept window
starts at t = 1, and one open quantitative extension of the bracket
to deeper windows.
