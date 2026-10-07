---
name: research/g2_divergence/c1/anchored_ray_family_l56/doors/depth_uniform_anchor_control
desc: |
  Open door: the missing ingredient of the exact-cover program --
  depth-uniform, value-pinned (+1-specific) control of unit-anchor
  membership, the exact gap stated by clause (e). Records what is
  proved about why cheaper substitutes fail (modulus closure,
  class-blind level data, coefficient-only mechanisms, classical
  counting statistics) and the quantitative fence posts standing on
  the barrier side.
tags: []
sources: []
status: open
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:46:11Z
---

# research/g2_divergence/c1/anchored_ray_family_l56/doors/depth_uniform_anchor_control

[[research/g2_divergence/c1/anchored_ray_family_l56/doors/_index|..]]

***

**Status: open** (the program the claim's clause (e) prices; no known
wall, no known route).

**The target.** Clause (e) proves that a positive-density anchored
family must draw anchors from depths growing like log x / log log x, so
an exact cover needs anchor-membership control UNIFORM IN DEPTH at that
growth rate. The control must moreover be VALUE-PINNED: +1-specific,
anchored at the orbit of 1 itself, not at its residue class -- clause
(f) shows membership facts do not transport between sign twins (5 is a
depth-1 anchor of the charter map and periodic under the 3n-1 cousin),
so no residue-class-level mechanism can carry it.

**Why the cheap substitutes fail -- what is on record.** Each of the
following is proved elsewhere in the tree and closes one road into the
gap. No single modulus 2 * 3^K determines even the one-step child
counts (the closure obstruction on the child-count identity, L36, with
explicit witnesses). Class-blind level-k derivations cap strictly below
completeness (the falsifier theorem of the barrier cluster, L16).
Coefficient-only mechanisms are sign-blind and refuted by the 3n-1
cycles (the b-blindness theorem
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]], the
exact carrier of that constraint). Counting statistics at the classical
input grade provably force no nontrivial density bound on the bad set
(the class-A barrier line, b2 family: the two-track witnesses L49 and
the Tao-grade boundary L437), although they do yield Terras-type
density-1 finite stopping time (L32).
Jointly: the gap is characterized from two sides -- this backward-tree
side (the forcing of (e)) and the barrier side, whose certified
level-exponent brackets (threshold floor L57; level-2 and level-3
brackets L89, L113, with windowed lower bounds from L58) have ceilings
that rise with the level but stay below 1 at every measured level --
consistent with, never proof of, the depth-uniform framing.

**First increments an opener could take.** A depth-window relaxation: control
anchors on depth windows [D, (1 + eps) D] rather than all depths at once, and
quantify what density that buys through (d)(ii). A consumer-driven sharpening of
the word bound (see the
[[research/g2_divergence/c1/anchored_ray_family_l56/doors/sharp_per_depth_asymptotics/_index|sharp_per_depth_asymptotics]]
door) changes constants, not the log x / log log x shape -- any real opening
must attack the uniformity quantifier itself, at the joint where the +1 is
consumed: the anchor orbit words.
