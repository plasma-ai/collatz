---
name: g2_divergence/L419_coset_minimum_reduction/leads/window_zone_localization
desc: |
  Lead (worth a note): the board's pinned danger witnesses all sit
  period-deep, far from the anchored windows -- the center gate
  splits into an anchor-local zone controlled unconditionally by
  size forcing and transport, and a generic-offset zone where the
  missing repulsion actually lives. Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/window_zone_localization

[[g2_divergence/L419_coset_minimum_reduction/leads/_index|..]]

***

**Status: open. Grade: worth a note.** Two independent recomputations
agree: the (19,12) principal-coset witness (element 1, period 1705)
sits at a period-deep offset -- roughly one-fifth of the period from
the anchor in the doubling convention, equivalently four-fifths in the
halving convention -- far outside every A-scale window, and the small
elements of that coset cluster at generic offsets. At deeper rungs
(author-recorded windowed scans, window 2e5, rungs through (149,94))
windowed minima sit at the Poisson D/W scale with no planted value in
any window. **Zone I** (anchor-local offsets, up to ~log2 D): covered
today, unconditionally, by the anchored floors and transport descent
of
[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index|transport_window_induction]];
the floors provably cover only a ~log2(D)/ord fraction of offsets.
**Zone II** (generic offsets): exactly the below-Legendre
accidental-smooth-remainder question of
[[g2_divergence/L419_coset_minimum_reduction/routes/planted_sunit_avoidance/_index|planted_sunit_avoidance]];
every pinned counterexample (the unwindowed FALSE witness, the
principal hover coset) lives here.

**Falsifiable prediction.** Every witness the source program pinned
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
