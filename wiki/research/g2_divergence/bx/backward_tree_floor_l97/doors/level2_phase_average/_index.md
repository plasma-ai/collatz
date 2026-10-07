---
name: research/g2_divergence/bx/backward_tree_floor_l97/doors/level2_phase_average
desc: |
  Open door: lift gamma above 1/4 from the SAME axiom subset by
  replacing the worst-case steering path with the level-2 phase
  average over the mod-9 doubling 6-cycle (integer transfer matrix,
  Perron-root certificate in exact rational arithmetic), then refining
  to deeper levels mod 27, 81, ..., which consume the backward package
  at those levels (BX(eps, 3) for level 3). Its first realized rungs
  are the level-2 and level-3 phase engines (L95 and L103).
tags: []
sources: []
status: open
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T22:31:39Z
---

# research/g2_divergence/bx/backward_tree_floor_l97/doors/level2_phase_average

[[research/g2_divergence/bx/backward_tree_floor_l97/doors/_index|..]]

***

**Status: open** (live way in; first rungs already realized
elsewhere).

**The idea.** The engine's gamma = 1/4 charges every split at the
worst-case steering distance 3. But the six unit classes form ONE
doubling 6-cycle with two live-branching phases: a vertex's future
splits depend only on its phase, so the tree's growth is governed by
an integer transfer matrix over the six phases rather than by the
worst path. A Perron-root certificate -- an integer vector u and a
rational rho with M u >= rho u componentwise, verified in exact
rational arithmetic -- lifts the floor exponent to log2(rho)-type
rates strictly above 1/4, from exactly the same axiom subset
(Ax2 + BX0/BX1/BX2 at levels 1-2 + BX3). Deeper levels (labels mod
27, 81, ...) refine the phase space and push further, consuming the
backward package at those levels (BX(eps, 3) for level 3).

**Where it stands.** The program's first rungs are realized: the
level-2 phase average lifts the floor exponent above 0.32 (L95) and the
level-3 certificate above 0.3867 (L103), with a windowed-format variant
certifying above 7/16 (L130). What remains open on this door: the deep-level
limit of the certified exponent within class generality (the
classical arithmetic-map optimization reaches 0.84; how much of that
is available class-wide, with C1-windows, is unquantified), and
whether the windowed format's additive-constant advantage can be
axiomatized cleanly at the package level.

**Why it matters here.** Nothing in this area consumes an
exponent sharper than 1/4 -- the no-go (iv) is exponent-insensitive
-- so the door is a sharpening program, not a blocker. It becomes
load-bearing only if a consumer appears that trades on the exponent
(e.g. an interlock where a class floor must beat a witness's density
budget).
