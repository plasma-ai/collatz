---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/window_zone_localization
desc: |
  Open lead: the board's pinned danger witnesses all sit
  period-deep, far from the anchored windows -- the center gate
  splits into an anchor-local zone controlled unconditionally by
  size forcing, and a generic-offset zone where the missing
  repulsion actually lives. Tier-0 lead material.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-10-07T20:47:18Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/window_zone_localization

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

***

**Status: open.** Two independent recomputations
agree: the (19,12) principal-coset witness (element 1, period 1705)
sits at a period-deep offset -- roughly one-fifth of the period from
the anchor in the doubling convention, equivalently four-fifths in the
halving convention -- far outside every A-scale window, and the small
elements of that coset cluster at generic offsets. At deeper rungs
(author-recorded windowed scans, window 2e5, rungs through (149,94))
windowed minima sit at the Poisson D/W scale with no planted value in
any window. **Zone I** (anchor-local offsets, up to ~log2 D): covered
unconditionally by the anchored size-forcing floors recorded on
[[research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/_index|transport_window_induction]];
that route's transport descent is strictly one-step and its
quantitative input is the missing windowed bound itself, so it adds
no unconditional reach. The floors provably cover only a
~log2(D)/ord fraction of offsets. **Zone II** (generic offsets): where
the missing repulsion lives; every pinned counterexample (the
unwindowed FALSE witness, the principal hover coset) lives here.
[[research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/_index|planted_sunit_avoidance]]
posed it as the below-Legendre accidental-smooth-remainder question,
but that route is dead (unplanted coset minima at A,K <= 12), so no
reduction of Zone II to that question stands.

**Falsifiable prediction.** Every witness the earlier record pinned
sits at offset far exceeding log2(D * D_prev) from every 3-adic
anchor. **Upgrade:** compute the anchor lattice and witness-to-anchor
distances at the first rungs; a witness NEAR an anchor breaks the zone
boundary and caps the transport induction's reach. **Rests on:**
author-recorded offset data; the wall-relevant window anchors are
still unidentified (the scope-fence seam) -- which zone the consumers
actually read is the load-bearing unknown.

**Sign-site.** Offsets are positions in the digit stream of -b/D at
the conductor -- the +1's carry ledger; the lead prices where in that
ledger the repulsion question genuinely sits.


**Exact descent-rate floor and valuation exchange.** For odd D>1 let

    b_(t+1) = (b_t + (b_t mod 2) D)/2,   0 < b_t < D.

For W={t_0,...,t_0+T-1}, m(W)>=b_(t_0)/2^(T-1), with equality exactly when
v_2(b_(t_0))>=T-1.  Hence every bound using only the anchor and T becomes
vacuous after logarithmically many steps.

The carry gives the sharper generic-offset structure: an odd state rebounds
above D/2, and every later small state lies in a halving run.  If
V_W=max_{t in W} v_2(b_t), splitting W at run boundaries gives

    m(W) >= min(b_(t_0)/2^v_2(b_(t_0)), (D/2)/2^V_W).

This is a reduction, not a bound: its entire price is control of V_W.
The price is exact at dyadic thresholds.  The borrow map is a bijection of
(0,D), with predecessor c -> 2c if 2c<D and c -> 2c-D otherwise, and for every
position s and v>=0,

    b_s < D/2^v  <=>  v_2(b_(s-v)) >= v.

Indeed the left side permits v backward doublings without reduction, and the
right side permits v forward halvings.  Thus shifting positions by v bijects
the high-valuation registers with the registers below D/2^v; for every window,

    m(W) < D/2^v  <=>  V_(W-v) >= v.

Equivalently, a dyadic window floor is exactly a valuation/zero-run cap on the
shifted window.  The bridge to the missing object of L419 (refuted as
written; its core carried by the qualified successor L568) is lossless;
the open problem is the valuation cap itself at generic offsets.

**Limits and falsifier.** A later halving run can fall below the bottom of the
initial run (D=13, anchor 3, window length 4 reaches 2), so no long-window floor
may retain only the initial run.  All statements here use section
representatives, not the quotient rotation.  The +D term in the odd transition
is the additive sign-site: it creates the rebound that makes the composite
floor possible.
