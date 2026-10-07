---
name: research/models_computation/terras_coding_nonregular_l69/doors/bounded_carry_route
desc: |
  Dormant door (reopening elsewhere): with R non-automatic, any
  automatic certificate family must route around the full coding
  relation. The live route is bounded-carry sub-relations — automatic
  slice by slice, but by L114 not regular at any fixed carry budget —
  and the exact question is which coverage fragments survive budgets
  growing with depth; that program is owned by the carry-language
  pages (L114, L115), with this theorem as its wall.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:52:31Z
---

# research/models_computation/terras_coding_nonregular_l69/doors/bounded_carry_route

[[research/models_computation/terras_coding_nonregular_l69/doors/_index|..]]

***

**Status: dormant here; the program lives on the carry-language
pages.** This theorem walls off the cheapest description of the
certificate layer: coverage statements quantifying over R cannot be
phrased in Buchi/automatic arithmetic through synchronized encodings
of R, because R is not automatic (not synchronized-regular, as
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]
states it). The constructive route around the wall restricts R to
sub-relations with bounded carry data. Each fixed-depth slice of such
a restriction is finite, hence automatic, but no fixed carry budget
gives one automaton over all depths (L114, below) — so the open
question becomes which coverage statements survive when the budget
grows with depth.

**Shape of the route.** Companion impossibility results (owned by
other pages of this area) sharpen the corridor: the fixed-carry
fragment language is itself non-regular
([[theory/models_computation/L114_carry_language_nonregular/_index|L114]]),
and bounded-excess
fragments at the certified heights E in {2, 4, 5, 6} (m = 3) lose
first-dip share exponentially along an explicit subsequence of jump
levels, while the height E = 12 already certifies the full family's
lower growth rate 19/10
([[theory/models_computation/L115_bounded_excess_fragments/_index|L115]],
the share collapse conditional on L497 and L498 as stated there) —
so an automatic certificate family is pushed toward GROWING carry or
excess structure, families indexed by growing budgets with
per-level effective data. This door records the wall's role in that
program; work on the fragments themselves belongs to their pages,
not here.
