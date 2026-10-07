---
name: research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template
desc: |
  Run the diagonal break's refutable mechanism template -- letter-1 ray
  segments, ray deaths mod 3, stem families, toll re-entries -- at
  the eleven frontier rungs (anchors other than 1). Portability is
  BOUNDED: rung trees have no loop edge, so only the ray arithmetic
  ports verbatim; "peaks" and "toll re-entry" need rung-side
  redefinition. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T20:55:18Z
---

# research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template

[[research/wall/wallb/excursion/diagonal_break_l314/doors/_index|..]]

***

The break's mechanism is a TEMPLATE, and its instance at the anchor
1 ([[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]],
continued past r = 24 by
[[theory/wall/wallb/excursion/L324_post_break_floor_law/_index|L324]])
is the only one that has been run. The template's ingredients are all
finitely checkable: letter-1 backward ray segments off tight window
members (the arithmetic u -> (2u - c)/3, integral on the residue
class 2 mod 3 at c = +1), ray deaths classified by the landing
residue mod 3 (L314's death at 111 == 0 mod 3; L324's hard/soft
classification at its named states), stem families (L324: the tight
witnesses at l = 21..28 are unique and share a 19-letter stem, and
the 9-letter prefix (4,5,1,1,3,4,2,2,4) carries every tight witness
through l = 28), and toll re-entries (L324: after the hard death at
111 the tight family re-enters off the l = 23 node, 167 -> 445 ->
593 -> 395, at cost +6 over three lengths).

The open leg: run this template at the eleven frontier rungs -- the anchors
u != 1 whose INTO-u trees the wall program prices -- and ask whether the same
ray-and-death arithmetic governs their increment tables. Portability is BOUNDED,
and the bound should be stated before any run is read: a rung tree has NO loop
edge at its root (the loop 1 -> 1 is special to the anchor, both signs), so only
the ray arithmetic -- fixed point x* = -c, descent at c = +1, mod-3 death --
ports verbatim; "toll re-entry" is priced on L324 along the anchor-rooted tight
family and "peaks" is defined on no claim page, so both need rung-side
definitions before they can be tested. The related
state-deduped dynamic-programming feasibility leg is recorded at
[[research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp/_index|L324's
frontier_rung_dp door]]; the value-law legs of the same program belong to L272's
and L264's pages (bare cites -- other strata own them). L273's transport theorem
pre-localizes where the sign can enter any such run.
