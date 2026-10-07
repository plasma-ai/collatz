---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/doors
desc: |
  Doors on L116: the tower kill (open -- forbid delta-geometric
  minima towers and collapse the family ceiling to m log m; must
  consume closure, per L118), floor growth N1 (open -- a superlinear
  m-growing cycle-length floor), and the m-aware margin bound N2
  (open -- polynomial-type linear-forms bounds structurally
  reproduce the log; an m-aware margin bound is beyond current
  technology).
tags: []
sources: []
created: 2026-07-23T17:12:37Z
updated: 2026-10-07T22:47:23Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/doors

[[research/g0_cycles/sdw_ceiling_anatomy_l116/_index|..]]

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/floor_growth/_index|floor_growth/]]: Door (open, route N1): beat the linear cycle-length floor by a log
factor -- prove K > C m log_2 K with C > 14.3 uniformly in m.
With the flat-case ceiling this closes the residual window, once
(C - 14.3) log_2 K exceeds log_2 R + c*, even without an m-aware
margin bound. All known m-growing floors are
linear (L >= m through SdW's Lemma 8 ratio bound); every stronger
printed floor is an m-free constant from verified computation.

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound/_index|m_aware_margin_bound/]]: Door (open, route N2): replace the two-log margin bound by
one whose strength grows with m. Any polynomial-type bound
Lambda > (cK)^{-A} reproduces the A log_2 K term in the crossing
-- a better Baker-grade constant cannot close the residual window;
what is needed is Lambda > eta^{-K/m}-type awareness, which no
current linear-forms technology provides. The log is structural.

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|tower_kill/]]: Door (open): kill integer realizability of the delta-geometric
minima towers T-real(m). A kill forces polynomially confined
spread and collapses the SdW family ceiling m delta^m to m log m
via the flat-case theorem. L118 proves the joint local layer
cannot do it -- realizers of every tower exist at every scale --
so any kill must consume the closure congruence; the live route
is L118's closure-coupled profile constraint door.

***

Three doors carry part C's exhaustive route map: the tower kill
removes the exponential allowance itself (and must route through
the closure congruence, per
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]), while floor
growth (N1) and the m-aware margin bound (N2) are the only two
inequality shapes that close the residual window a total kill
leaves behind. All three are open; N2 carries an explicit argument
for why better linear-forms constants cannot help.
