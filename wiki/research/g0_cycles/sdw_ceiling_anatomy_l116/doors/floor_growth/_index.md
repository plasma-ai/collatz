---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/doors/floor_growth
desc: |
  Door (open, route N1): beat the linear cycle-length floor by a log
  factor -- prove K > C m log_2 K with C >= 14.3 uniformly in m.
  With the flat-case ceiling this closes the residual window even
  without an m-aware margin bound. All known m-growing floors are
  linear (L >= m plus the run condition); every stronger printed
  floor is an m-free constant from verified computation.
tags: []
sources: []
status: open
created: 2026-07-23T17:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/doors/floor_growth

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/_index|..]]

***

**Status: open.**

**The question.** Part C's window is 1.7095 m < K <
m (14.3 log_2 K + log_2 R + c*). Its lower edge is linear in m
because every known m-growing floor is: the printed route is
L >= m (each circuit has at least one even step) combined with the
run-condition ratio bookkeeping, and it yields K > 1.7095 m and
nothing faster. Route N1 asks for a superlinear floor -- K >
C m log_2 K with C >= 14.3, uniformly in m -- which against the
flat-case ceiling closes the residual window with no new margin
technology at all.

**What the printed record offers.** The strong printed floors are
m-free constants of verified computation (1.1173e17, 7.5311e11,
9.0240e8 per range; 7.20e10 unconditional from the published
Hercher corollary, 1.375e11 conditional on the 2^71 verification
floor -- L4 territory). Fixed constants cannot close a window whose
lower edge must grow with m; the certified crossover on the claim
page (window opens at m* in (2.3e8, 2.6e8) against the conditional
floor at R = m) prices this exactly.

**The paper's own pointer.** Simons-de Weger's closing assessment
(Sec. 8, p. 16) points at exactly this side: "Given the state of
affairs in transcendence theory, we think that further improvement
to Theorem 3 should come from sharpening the lower bounds for K" --
the ceiling side is nearly saturated within the real-variable frame,
and the paper's own border commentary records that the one
floor-coupled border (90/91) already moves with the lattice
computation spent on it.

**Obstruction shape.** A superlinear floor is a statement that long
cycles cannot be circuit-efficient: K/m -> infinity forces
per-circuit run lengths to grow. Nothing in the local layer can
force this ([[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]:
every circuit pattern is realized segment-wise, unit-run towers
included), so like the tower kill, route N1 must consume closure --
but unlike the tower kill it may also come from computation: any
verified floor that grows with m (a per-m lattice elimination pushed
to unbounded m, in the style of the printed 78-90 range) would open
this door m-range by m-range.
