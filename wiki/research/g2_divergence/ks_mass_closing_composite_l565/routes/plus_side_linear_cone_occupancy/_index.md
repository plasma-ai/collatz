---
name: research/g2_divergence/ks_mass_closing_composite_l565/routes/plus_side_linear_cone_occupancy
desc: |
  Open route: an in-strip plus-side ride is pinched into
  an exact linear value cone by the lambda ledger alone, so the
  in-strip-forever adversary of the +1-only pinch face is exactly
  the positive-fraction dyadic-occupancy adversary -- plus-side in-strip
  finiteness follows from NO-PERSISTENT-DENSITY, a statement far
  weaker than the KS-mass close, measured in occupancy mass rather
  than ledger positivity. Tier-0 lead material, not probed; the
  probed copy under L416 is the one to consume.
tags: []
sources: []
status: open
created: 2026-07-26T09:15:00Z
updated: 2026-10-07T21:16:46Z
---

# research/g2_divergence/ks_mass_closing_composite_l565/routes/plus_side_linear_cone_occupancy

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/_index|..]]

***

**Status: open.** Reformulation route on the strip
face, built on the twin-side treatment of the sign separator
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0 per the live
ledger row).

**Pre-probe copy.** This copy predates the route's first probe: the probed
copy, with its evidence leg, lives under L416 at
[[research/g2_divergence/ks_mass_closing_composite_l416/routes/plus_side_linear_cone_occupancy/_index|L416's copy]];
consume the probed copy, never this one. Corrected on 2026-10-07 to match it:
the forced occupancy is positive-fraction, not density-one, and the 106-step
exhibit is a box-scoped maximum, not a champion.

**The linear cone (author-recorded derivation, four displayed lines from
L321(i) alone).** Let a T-orbit from x_0 have its parity word in STRIP(B)
up to time k. From the lambda ledger x_k = 2^(delta_k) (x_0 + Lambda_k)
with per-odd-step increment (1/3) 2^(-delta_j): increments lie in
[(1/3) 2^(-B), (1/3) 2^B]; O_k lies in [(k-B)/L3, (k+B)/L3]; hence

    2^(-B) (x_0 + (k-B) 2^(-B)/(3 L3)) <= x_k <= 2^B (x_0 + (k+B) 2^B/(3 L3)).

An in-strip ride lives in an exact LINEAR value cone x_k = Theta_B(k). The
cone holds exactly on the recorded 52-step STRIP(2) exhibit and on a 106-step
STRIP(3) exhibit (author-recorded computation). These are box-scoped maxima
(odd seeds below 2^14 and 2^17), not global champions: L416's copy certifies
both by exact integer arithmetic, together with a longer 142-step STRIP(3)
ride.

**The implication.** Via the earlier record's dyadic-block occupancy clause
(registry row L325(c), proved, tier 1 per the live ledger row), linear value
growth confined to a strip window forces positive-fraction occupancy of
dyadic blocks at infinitely many scales (positive fraction, not occupancy
tending to one: the pigeonhole on L416's copy delivers the constant
3/(4 4^B)). So the in-strip-forever adversary of L321(iv)'s +1-only pinch
face is exactly the **positive-fraction dyadic-occupancy adversary**, and
plus-side in-strip finiteness follows from:

> **NO-PERSISTENT-DENSITY**: no divergent T-orbit occupies a positive
> fraction of a dyadic block at infinitely many scales.

Implication direction: NO-PERSISTENT-DENSITY implies plus-side in-strip
finiteness (bridge = the cone plus the L325(c) consumption; a one-page
write-up, no new instruments). Relative to the DIV-face close the
statement is weaker-but-informative -- the KS-mass composite implies far
more; the value is that the twin theorem becomes the easy bounded-box sign
of one two-sided ledger pinch while the plus side is controlled by a genuinely
different quantity (occupancy mass, not ledger positivity).

**Posed sub-problem.** Attempt NO-PERSISTENT-DENSITY
from in-tree rows at their recorded standing -- the dwell caps of registry
row L343(b) and the entry/landing caps of registry row L330(b)/(d) -- plus
at most one new counting lemma. If it composes, a corner of the strip face
closes at composable tier; if it visibly cannot, the failure isolates which
entry class (down-entries at density) carries the remaining strip
difficulty -- informative for the DIV-face program either way.

**First probe.** Adversarial one-page write-up of cone + pigeonhole;
re-verify the cone on the two exhibits by exact integer arithmetic.
Neither has been run on this copy; L416's copy records the run and its
evidence.

**Registers.** State machine: the strip automaton reading the parity word,
the +1 entering as the Lambda increment at each odd transition. Geometric:
the cone is the horocyclic shadow of the affine walk at bounded height
(see the affine walk lead under
[[research/g2_divergence/coset_minimum_reduction_l568/leads/affine_iwasawa_walk_home/_index|L568]]).

**Sign-site.** The +1's own Lambda stream finances exactly the linear
growth that the occupancy argument kills -- the pinch is accounted for where
the stream feeds.

**Fences.** Consumes the strip hypothesis only; no Fourier object (the
L545 pricing is not touched); no Baker input; the L566 RIDER is not spent.
