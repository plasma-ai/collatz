---
name: research/wall/chains
desc: |
  The chains family: what a value-reading floor on INTO-1 odd chains can
  say. A realized chain is its margin data (r, E, rho, c), so every
  floor in the VR hierarchy factors through per-class rho-floors mu_c(r,
  E); the VR1 kill, Direction-B confinement with its closure at r <= 5,
  the C2'b theorem at r <= 6, the congruence-skeleton-forced corner, and
  the wall-datum point theorem make that precise. Open: the uniform-in-r
  mechanism behind the r <= 6 closures (the r = 7 frontier).
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T21:49:57Z
---

# research/wall/chains

[[research/wall/_index|..]]

[[research/wall/chains/c2b_theorem_r6_l224/_index|c2b_theorem_r6_l224/]]: Approaches to C2'b beyond L224's theorem at r <= 6. The one open
door is the r >= 7 frontier: the finite per-r Direction-B procedure
(V-table, very-high census, lattice and peel closure) stays cheap to
run, but the missing piece is a uniform-in-r mechanism. First data:
the trailing-one ladder rho -> 3 rho + 2^E is a realization
injection (r, E, -1) -> (r+1, E+1, -1) proved at every r; its
minima preservation mu_-(r+1, E+1) = 3 mu_-(r, E) + 2^E holds on
the executed censuses but is unproved, and the very-high census
grows by new top classes only (counts 2/4/5 at r = 4/5/6), its
boundedness unproved.

[[research/wall/chains/congruence_skeleton_corner_l233/_index|congruence_skeleton_corner_l233/]]: Open questions left by L233's congruence-skeleton closure of the
blocked corner: whether the class-agnostic cascade closes all
blocked classes (the full cokernel characterization); whether minima
are preserved on the trailing-loop ladder, where the append
injection gives mu(r+1, E+shift) <= 3 mu(r, E) + 2^E, L243
characterizes equality and settles r = 1, and the census counts
21/41 and 9/34 exact pairs; and source-side per-residue minimality
beyond t <= 3 (an enumeration fact at t <= 3 only).

[[research/wall/chains/direction_b_closure_r5_l245/_index|direction_b_closure_r5_l245/]]: Approaches to extending L245's Direction-B closure past r = 5. The
claim's mechanism reduces each fixed r to a finite procedure
(V-table, strip census, floor/spacing/peel closure); that procedure
was run and closed at r = 6 by L224, so the extension door is
walled by theorem. The live question, a uniform-in-r mechanism for
r >= 7, is recorded on L224's r7_frontier door rather than here.

[[research/wall/chains/direction_b_confinement_l216/_index|direction_b_confinement_l216/]]: Approaches to the residual L216 leaves open: C2'b Direction B on
the very-high non-bar -1 classes at r >= 3 beyond the extended
caps, the exact residual after the uncapped closures (r <= 2,
bar-attaining, non-very-high) and the two window-lattice cells
(4, 6) and (4, 8). Successor claims close it at r <= 5 (L245) and
r = 6 (L224); at r >= 7 it is live and no residual member is known
-- a certified undercut would be a C2'b counterexample, emptiness
everywhere is C2'b in full.

[[research/wall/chains/vr1_kill_l214/_index|vr1_kill_l214/]]: Approaches around L214's Lemma Q decomposition, in which the
per-residue offsets between a -1 source class and its blocked +1
partner are quantized to the lattice 3^r 2^k and only their sign
carries content. The dormant question is whether any of the three
negative cells within the enumeration caps (the K2 witness hits at
t = 1, 2, 3) is forced by (r, E, k) data alone, through a level-up
identity predicting the offset sign, or whether the 3-cell residue
is irreducibly enumerative. Unpushed.

[[research/wall/chains/wall_datum_point_l234/_index|wall_datum_point_l234/]]: Approaches to sign consumption at fixed integers, the residual L234
leaves after minting the pole p_{q,c} = -c/q as a point of Z_2. A
consuming mechanism must anchor on one of the two poles and draw an
integral-orbit conclusion that changes under the anchor swap
without regenerating the letter field. Nothing has passed this bar:
both known exhibits are sigma-variant and adjudicated blind -- the
shell order flip a faithful reader of the point's location, priced
at port depth zero, and the anchor-product law reading only the
product of map sign and anchor sign.

***

The chains family asks what a value-reading floor on INTO-1 odd chains can say.
Every floor in the VR hierarchy factors through per-class rho-floors, and the
VR1 kill, Direction-B confinement and the wall-datum point theorem make that
precise; the live door is the uniform-in-r mechanism behind the r <= 6 closures,
at the r = 7 frontier.
