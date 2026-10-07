---
name: research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp
desc: |
  Seed this page's state-deduped level DP at each of the eleven
  frontier rungs, both signs, r <= 26, and read their increment
  tables the way this stratum read the anchor's. Gate 0: reproduce
  the committed r <= 7 rung tables exactly before relying on any
  new cell. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:20:00Z
updated: 2026-10-07T20:58:04Z
---

# research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp

[[research/wall/wallb/excursion/post_break_floor_law_l324/doors/_index|..]]

***

The state-deduped level DP of L324's second route makes rung extension
cheap: it runs both signs to r = 28 in seconds at the anchor, and rung trees are
structurally SIMPLER (no loop edge at the root). The open leg: seed the same DP
at each of the eleven frontier rungs (L264's five at c = +1 and six at c = -1),
to r <= 26, and read the resulting B_u/dB_u increment tables through this
stratum's lens (floors, splits, ray segments, deaths). Gate 0, before relying on any new cell: reproduce the
committed r <= 7 rung tables exactly -- the pinned regression values live with
the spine-growth chapter. The value-law reading of those tables (the D_r
regularity program around L264/L272) belongs to the value-law stratum; this door
records only the DP feasibility leg. The companion mechanism-template leg lives
on
[[research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template/_index|L314's
mechanism_template door]].
