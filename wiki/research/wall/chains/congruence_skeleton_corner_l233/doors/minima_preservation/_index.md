---
name: research/wall/chains/congruence_skeleton_corner_l233/doors/minima_preservation
desc: |
  OPEN (locus characterized): mu-equality on the trailing-loop
  ladder. The append injection proves mu(r+1, E+shift) <=
  3 mu(r, E) + 2^E on every realized pair; the equality locus is
  the subject of L243 (EQ-CHAR: equality iff the ladder branch
  weakly undercuts every u-anchored branch), which settles r = 1
  exactly and leaves the subfamily/frontier question open.
tags: []
sources: []
status: open
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T21:11:08Z
---

# research/wall/chains/congruence_skeleton_corner_l233/doors/minima_preservation

[[research/wall/chains/congruence_skeleton_corner_l233/doors/_index|..]]

***

**Status: open** (the equality locus this door named is the
subject of [[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]],
which characterizes it without settling the frontier question below).

**The problem.** The margin-Collatz append law injects every chain of
a realized class into the class one loop later (rho' = 3 rho + 2^E,
same v_0), proving the <= direction of the ladder at both signs
(E-shift 1 at c = -1, E-shift 2 at c = +1). Whether the injection
PRESERVES MINIMA — mu equality rather than <= — is this door's
question. Equality fails at some pairs (L243, below), so the open part
is its locus; restricted to the very-high non-bar -1 classes it is the
uniform-in-r mechanism's minima-preservation gap on the r >= 7
frontier (cf. [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]'s
door).

**What landed.** [[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]]
gives the last-step dichotomy and EQ-CHAR: equality at (r, E) holds
iff the trailing-ladder branch weakly undercuts every u-anchored
loop-free branch at (r+1, E+s) — a finite comparison of anchored
census tables per cell — and settles r = 1 exactly (EQ(1, E) iff
E in {1, 3, 5} at c = -1, {2, 4, 6} at c = +1; eventually constant
FALSE). Equality does NOT hold universally; the live question is the
locus, not the law. The canonical margin-Collatz/append-law page is
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]].

**First data.** At L233's fence (q = 3, r <= 5, E <= 16, letters
<= 16) the census is two-sided: c = -1 has 41 ladder pairs, 21 exactly
equal; c = +1 has 34 pairs, 9 exactly equal. The split is data, not
a limit claim — the caps are loud. A proof of equality on any
natural subfamily (e.g. the very-high classes, where the -1 ladder is
observed exact on every executed census pair) would directly feed the
r >= 7 frontier; L243's beater censuses (which anchor values u and
entry letters win when equality fails) are the working material.
