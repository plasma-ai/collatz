---
name: research/g2_divergence/realization/full_window_subtree_l87/doors/t0_window_variant
desc: |
  Walled door: the t >= 0 window variant (keep children
  t = 0..3^h - 1). Every eps = 1 node keeps the contracting child
  v_0 = (2u - 1)/3 < u, descending chains break complete
  enumeration, and the observed near-density exponent of that
  variant is an artifact of boundary-truncated counting. A denser
  windowed system wanting t = 0 mass must carry the contraction
  bookkeeping as first-class state.
tags: []
sources: []
status: walled
created: 2026-07-23T22:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/realization/full_window_subtree_l87/doors/t0_window_variant

[[research/g2_divergence/realization/full_window_subtree_l87/doors/_index|..]]

***

**Status: walled.**

**The variant.** Take the kept window at t = 0..3^h - 1 instead of
t = 1..3^h. The window is still full (3^h consecutive children),
so the stationary structure (a) survives; what breaks is (b).

**Why this cannot work as posed.** Every eps = 1 node keeps the
contracting child v_0 = (2u - 1)/3 < u. Contractions sustain
wherever the 3-adic data permits (e.g. u == 8 mod 9 continues one
more contraction), producing descending chains with ratio ~(3/2)^j:
members <= x acquire ancestors arbitrarily far above x, so NO
enumeration pruned at any fixed multiple of x is complete — (b)(ii)
fails structurally, not by a cap choice. The walling is the
expansion theorem itself: completeness of pruned enumeration is
equivalent to excluding the contracting branch, which the t >= 1
design does uniformly (_proof.md (b)).

**The trap this documents.** A naive per-decade exponent readout of
the t >= 0 variant looks near-density (~0.9-1.0), but both the
brute count and the matching recursion undercount the same
truncated tail, so their agreement proves nothing — finite
verification cited as more than base-case coverage. Any future
denser windowed system that wants the t = 0 mass must carry the
contraction bookkeeping (which chains descend from above the
horizon, and how far) as first-class state rather than pruning and
hoping.
