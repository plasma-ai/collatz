---
name: research/wall/foundations/obstruction_stratification_l44/doors/regime_ii_kill
desc: |
  Open door: the (v)(D) bounded-above kill — prove that no
  divergent positive C-orbit has window discrepancy bounded above
  (crash stratum and regime II proper both uninhabited). The
  family's live target. Density hypotheses provably cannot close
  it: the level-1 marginal Sturmian stratum passes every density
  constraint and attains the depth-2 bound with equality; a kill
  must consume positivity/integrality. Successor terrain: entry
  tracking (L65, L332, L334).
tags: []
sources: []
status: open
created: 2026-07-23T21:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/foundations/obstruction_stratification_l44/doors/regime_ii_kill

[[research/wall/foundations/obstruction_stratification_l44/doors/_index|..]]

***

**Status: open** (the family's sharpest named target; live, with
successor terrain under work elsewhere in the corpus).

**The target.** Clause (v)(D): prove that no divergent positive
C-orbit has window discrepancy bounded above. By the regime
trichotomy this splits into killing the crash stratum (bounded above,
unbounded below) and regime II proper (all-window |D| <= W) — the
balanced core is the sharpest sub-target: a hypothetical divergent
orbit confined to a finite (v,t) alphabet, growing EXACTLY linearly,
driven by the additive +1 channel alone, with the multiplicative term
6^{D_p} x_0 bounded. The claim's own envelopes make such an orbit an
extraordinarily rigid object; the door is to show it does not exist.

**Why density cannot open it.** The level-1 marginal Sturmian stratum
is the standing wall against every statistics-shaped attack: it
satisfies L31's density window (all-window |D| <= 1 forces prefix
density -> alpha inside the closed window) and attains L45's depth-2
re-entry bound with exact equality (the v = 1 frequency along
s(alpha) is exactly log2(4/3)). Any hypothesis that the stratum
satisfies cannot imply the kill — so no per-window density floor, no
prefix-density refinement, and no (v,t)-frequency sharpening of L45
suffices. What the stratum does NOT have is an integer realization
beyond finite depth: the kill must consume positivity/integrality —
the sign of the +1 against Z+ — which is precisely the content that
survives nowhere else in the package (clause (vi): everything but
(v)(D) is sign-blind).

**Shape of an attack.** The natural program is entry tracking: a
regime-II orbit's odd steps enter a fixed finite set of (v,t) letter
types, so each letter type defines an arithmetic entry condition
(a residue tower via the cylinder structure of (iii)), and the
additive channel forces the orbit to keep satisfying all of them
simultaneously while growing linearly. Single-germ cases of this
program — killing specific letters or specific germs by congruence
descent — are the successor terrain filed at
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]],
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]],
and
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]].
What remains open here is the
general statement: no assembly of admissible letters supports a
divergent positive orbit with bounded-above window discrepancy.

**What opening it would take.** A mechanism that turns "exactly
linear growth over a finite alphabet" plus integrality into a
contradiction — candidates are congruence obstructions accumulated
along the residue towers (the entry-tracking route), a potential
argument that is genuinely per-window (which L31's caveat (v)(a)
shows the density inventory cannot supply), or a rigidity statement
for the additive channel S_p itself. Any successful form must fail
for 3n-1 (which HAS positive expanding cycles) — a useful smell
test for proposed attacks.
