---
name: models_computation/L69_terras_coding_nonregular/doors/bounded_carry_route
desc: |
  Dormant door (reopening elsewhere): with R non-automatic, any
  automatic certificate family must route around the full coding
  relation. The live route is bounded-carry sub-relations — regular
  by construction — and the exact question is which coverage
  fragments survive the bound; that program is owned by the
  carry-language pages (L114, L115), with this theorem as its wall.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-07-23T17:15:38Z
---

# models_computation/L69_terras_coding_nonregular/doors/bounded_carry_route

[[models_computation/L69_terras_coding_nonregular/doors/_index|..]]

***

**Status: dormant here; the program lives on the carry-language
pages.** This theorem walls off the cheapest description of the
certificate layer: coverage statements quantifying over R cannot be
phrased in Buchi/automatic arithmetic through synchronized encodings
of R, because R is not automatic. The constructive route around the
wall restricts R to sub-relations with bounded 3-adic carry data,
which ARE automatic — and the open question becomes which coverage
statements survive the bound.

**Shape of the route.** Companion impossibility results (owned by
other pages of this area) sharpen the corridor: the fixed-carry
fragment language is itself non-regular
([[models_computation/L114_carry_language_nonregular/_index|L114]]),
and bounded-excess
fragments lose first-dip share exponentially for small bounds while
a moderate bound already carries the family's certified growth rate
(L115) — so any automatic certificate family must carry GROWING
carry or excess structure, families indexed by growing budgets with
per-level effective data. This door records the wall's role in that
program; work on the fragments themselves belongs to their pages,
not here.
