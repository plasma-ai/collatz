---
name: research/spine_potential/germ_channel_lockin_l112/doors/refute_lockin_ultrametrics
desc: |
  Walled door: refute (i)-(iii) by independent recomputation --
  the height spectrum over all germ pairs, integer-entry fuzz of
  the lock-in identities, the dichotomy at every in-lock point
  against every germ point, and the boundary witnesses end to end
  plus fresh configurations. Cannot work: each identity is exact
  ultrametrics from Lemma V, and every hunt confirms it.
tags: []
sources: []
status: walled
created: 2026-07-23T12:55:00Z
updated: 2026-10-07T21:14:20Z
---

# research/spine_potential/germ_channel_lockin_l112/doors/refute_lockin_ultrametrics

[[research/spine_potential/germ_channel_lockin_l112/doors/_index|..]]

***

Walled by the claim's own proof -- the brick is a theorem,
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]], proved and
author-recorded at tier 0; the hunts are re-armed in the claim's evidence.

**The approach.** Attack (i)-(iii) with independent implementations,
relying on nothing from the claim's own machinery. Four hunts. (1) Height
spectrum: recompute H = v2(c - xi') over ALL ordered pairs of distinct
germ points of the three cycles and hunt a pair breaking H_max = 5 at
(-5, -37). (2) Lock-in: fuzz integer entries at every phase of every
cycle across a spread of exact depths and hunt a violation of the
residual identity v2(m_t - c_t) = d - h, of the divergence residual
min(A, B), of the ledger consumed = d + (A - B)^+, or an odd point with
consumed < d that is not in-lock. (3) Dichotomy: at every in-lock point
of the fuzz, against every other germ point including same-cycle
phases, hunt an off-tie arrival differing from min(r, H) or a tie
arrival below H + 1 -- any hit inhabits the strict-horizon forbidden
region. (4) Boundary: recompute the pinned witness table end to end on
true orbits and hunt a failure of the exact d1/consumed/d2 triple; then
build fresh exit configurations at other pairs, phases, and target
depths above H_max and hunt a congruence obstruction (an empty class).

**The wall.** Each hunt is aimed at an exact identity with a two-line
ultrametric proof. The residual identity is difference transport
through shared affine blocks (odd multiplier, exact halvings); the
ledger is the identity A - min(A, B) = (A - B)^+; the dichotomy is the
v2 sum rule on m - xi' = (m - c) + (c - xi'); nonemptiness of every
boundary class is V1 of
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]]. A
counterexample to any hunt would refute Lemma V or the ultrametric axioms of
v2 themselves. The fuzz (tens of thousands of in-lock point/germ-pair
checks) and the fresh boundary configurations all confirm; the hunts
are kept armed as evidence legs so any future drift re-fires them.
