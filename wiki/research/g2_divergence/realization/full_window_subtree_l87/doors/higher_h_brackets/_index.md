---
name: research/g2_divergence/realization/full_window_subtree_l87/doors/higher_h_brackets
desc: |
  Open door: certify exponent brackets theta(W_h) for h >= 2. The
  h = 1 scheme -- per-window weighted domination above, max-k
  comparison rows below, all in exact rationals -- applies per
  fixed h with more node types and wider windows; the interesting
  question is whether theta(W_h) stays boundedly below 1 as h
  grows, quantifying how much density fixed windows forgo.
tags: []
sources: []
status: open
created: 2026-07-23T22:05:00Z
updated: 2026-10-07T21:08:37Z
---

# research/g2_divergence/realization/full_window_subtree_l87/doors/higher_h_brackets

[[research/g2_divergence/realization/full_window_subtree_l87/doors/_index|..]]

***

**Status: open.**

**The question.** The bracket (e) certifies theta(W_1) in
[3/20, 2/5]. The certification scheme is h-generic: node types
(eps, sterile-offset data), per-window weighted domination for the
upper half, max-k comparison rows for the lower, every inequality a
pure-integer power comparison. Running it at h = 2, 3, ... yields
certified brackets for theta(W_h).

**Why it is worth opening.** W_h keeps 2 * 3^(h-1) fertile branches
per node out of windows of width 3^h, at sizes up to
2^(eps+2*3^h) u / 3 — the exponent should rise with h (more
branches) while staying below 1 (the sizes grow much faster than
the branch count). A certified sequence theta(W_h) with an explicit
sup < 1 would turn the qualitative moral "stationary fixed-window
exactness is sub-density" into a uniform quantitative wall over ALL
window depths; a sequence approaching 1 would locate exactly how
much density the zero-boundary discipline forgoes. Either outcome
sharpens the boundary-consumption frame. The h = 1 evidence
infrastructure (type tables, entry-bound certification) is directly
reusable; the work is in the growing type census (2 * 3^(h-1)
fertile branches per node, each with its own size index and child
type) and in choosing weight vectors, plausibly by exact Perron
iteration as in the level-2 barrier's certificate machinery.
