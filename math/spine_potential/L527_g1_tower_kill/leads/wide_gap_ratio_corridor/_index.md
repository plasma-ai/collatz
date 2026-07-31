---
name: spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor
desc: |
  Dead: the proposed wide-gap geometric enemy corridor (run ratio
  R in (5/3, ~1.767), gap fraction beta dodging every recorded
  instrument) does not exist. With the prior-run index convention
  d_i/A_i -> R − 1, the block-height quotient's normalized log tends
  to R + beta − log2 3 > 0 for all R > 5/3, so block height fires
  throughout the claimed region; surplus and virtual LOCK fire too.
  Reopens only for nongeometric schedules or on dropping a named
  hypothesis of the asymptotic computation.
tags: []
sources: []
status: dead
created: 2026-07-31T11:35:00Z
updated: 2026-07-31T11:35:00Z
---

# spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

***

**Status: dead (tier-0 record; the obstruction is structural, not sampled —
kept on the ladder so the corridor is never re-bought).**

## The idea as proposed

Geometric schedules `d_{i+1} ~ R·d_i` with run ratio `R in (5/3, ~1.767)`
and gap fraction `beta in ((3R − 5)/2, log2(3/2) − (R − 1)/R)` were proposed
as DIV*∧H1 enemies (score-bounded, pd-rich with growing margin) dodging
every recorded instrument — block height silent, virtual LOCK silent,
surplus satisfied, conductor floor silent, discharge inapplicable — because
every DIV*-era pd-cone calibration had used gap-1 words.

## The obstruction (exact; machine-established and then made structural)

The proposal rested on an index error. With the corpus's prior-run
convention `A_i = sum_{h<i} d_h`, a geometric schedule has
`d_i/A_i → R − 1` (0.7 at `R = 1.7`), not `(R − 1)/R` (0.4118...). Exact
consequences, verified on the `(R, beta) = (1.7, 0.1)` floor-geometric word
over fourteen blocks and then closed asymptotically:

- the block-height quotient is NOT silent: its floor logarithm rises from
  121 to 30,403 across the exact table; structurally, for every schedule
  with `d_{i+1}/d_i → R > 1`, `g_i/d_i → beta >= 0`, and bounded height
  integer `H_i`, the normalized limit is
  `log2(Phi_i)/A_i → R + beta − log2 3`, which is positive for ALL
  `R > 5/3` even at `beta = 0` (certificate `3^3 < 2^5`) — block height
  fires throughout the whole claimed region;
- the virtual LOCK fires likewise (floor log 120 → 30,402);
- the surplus deficit has certified lower bound `5(d − Delta) > 141,416` by
  block 13 (recurrence on `Q_i = 5d_i − 3A_i`, which diverges), so no fixed
  seed constant satisfies the surveyed surplus inequality;
- the word does satisfy H1's run-start inequalities and DIV*
  (`floor(log2 P) = 68,377` at block 13) — it is a genuine member of the
  intended class; the class is simply not instrument-silent;
- boundary/interior controls at four exact H1-compatible points have last
  quotient floor logs 3,433 / 10,560 / 19,807 / 21,394, while the
  below-threshold control `(R, beta) = (3/2, 0)` falls to −1,352 — the
  computation distinguishes the sign it claims to.

**What died:** the geometric beyond-`5/3` corridor IDEA, not merely its
`(1.7, 0.1)` instantiation — rounding cannot repair it.

**Reopen condition:** a nongeometric schedule design (the normalized limit
above is specific to `d_{i+1}/d_i → R`), or dropping one of the named
hypotheses of the asymptotic computation (bounded `H_i`; `g_i/d_i`
convergent). Any surviving wide-gap enemy lives there.

## What the death buys

The pd-cone calibration inventory extends past gap-1 words with a signed
verdict: on geometric wide-gap ground the existing instruments (block
height; virtual LOCK; surplus) are NOT blind — the gap-1 conflation in the
staircase spec suggested blindness that is not real. The spec correction on
the consuming route
([[spine_potential/L527_g1_tower_kill/routes/countable_family_exclusion_map/_index|countable_family_exclusion_map]]'s
calibration inventory and the exit-law kill battery) is the owner's owed
action, recorded here so the enemy family is never re-derived from the
conflated cone.
