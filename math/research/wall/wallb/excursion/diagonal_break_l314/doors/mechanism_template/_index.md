---
name: research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template
desc: |
  Run this page's refutable mechanism template -- letter-1 ray
  segments, ray deaths mod 3, stem families, toll re-entries -- at
  the eleven frontier rungs (anchors other than 1). Portability is
  BOUNDED: rung trees have no loop edge, so only the ray arithmetic
  ports verbatim; "peaks" and "toll re-entry" need rung-side
  redefinition. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template

[[research/wall/wallb/excursion/diagonal_break_l314/doors/_index|..]]

***

The break's mechanism is a TEMPLATE, and this page's instance is the
only one that has been run. The template's ingredients are all
finitely checkable: letter-1 backward ray segments off tight window
members (the arithmetic u -> (2u - c)/3 on the residue class
2 mod 3), ray deaths classified by the landing residue mod 3, stem
families (the tight witnesses at l = 15..24 share a common early
word segment -- the census records a 9-letter shared prefix carried
by every tightest member from l = 21 to 24), and toll re-entries
(re-entering the window after a death by paying a bounded letter
surcharge).

The open leg: run this template at the eleven frontier rungs -- the anchors
u != 1 whose INTO-u trees the wall program prices -- and ask whether the same
ray-and-death arithmetic governs their increment tables. Portability is BOUNDED,
and the bound should be stated before any run is read: a rung tree has NO loop
edge at its root (the loop 1 -> 1 is special to the anchor, both signs), so only
the ray arithmetic -- fixed point x* = -c, descent at c = +1, mod-3 death --
ports verbatim; "peaks" and "toll re-entry" are defined here against the anchor
ride and need rung-side redefinition before they can be tested. The related
state-deduped dynamic-programming feasibility leg is recorded at
[[research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp/_index|L324's
frontier_rung_dp door]]; the value-law legs of the same program belong to L272's
and L264's pages (bare cites -- other strata own them). L273's transport theorem
pre-localizes where the sign can enter any such run.
