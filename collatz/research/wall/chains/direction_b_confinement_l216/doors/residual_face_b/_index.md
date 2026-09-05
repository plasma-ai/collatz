---
name: research/wall/chains/direction_b_confinement_l216/doors/residual_face_b
desc: |
  Open door out of L216: C2'b Direction B on the very-high non-bar
  -1 classes at r >= 3 beyond the extended caps -- the exact
  residual after the uncapped closures and the two window-lattice
  cells. Closed at r <= 5 (L245) and r = 6 (L224); live at r >= 7.
tags: []
sources: []
status: open
created: 2026-07-23T20:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/chains/direction_b_confinement_l216/doors/residual_face_b

[[research/wall/chains/direction_b_confinement_l216/doors/_index|..]]

***

**Status: open.**

**The terrain.** After L216's closures, the only classes on which
C2'b Direction B is undecided are the very-high non-bar -1 classes
at r >= 3: mu_-(r, E) in (2^{E+1}, 2^{E-r} bar_3(r)],
non-bar-attaining, beyond the extended enumeration caps. Any
undercut candidate there is odd, sits in [2^{E+1}, mu_-(r, E)), and
is pinned to the residue -2^E mod 3^r -- the window-lattice filter
that emptied the two in-cap cells. A certified undercut anywhere
would be a C2'b counterexample of the highest grade; emptiness
everywhere is C2'b in full (Direction A being the L213 equality
theorem).

**State of the door.** The r <= 5 terrain is closed by L245 and the
r = 6 terrain by L224 (successor claims extending the window-lattice
mechanism up the tower). The live residual is r >= 7. No very-high
non-bar class is exhibited there; whether the band is
even inhabited at large r is itself open (Lemma U bounds the band's
width by (3/2)^r, growing -- the filter, not the band, is the
constraint that has closed every case so far).

**Ways in.** (1) Extend the window-lattice closure: parity + mod-3^r
pinning empties windows whenever mu_- - 2^{E+1} < 2 * 3^r; quantify
how the gap grows with r. (2) A structural bound forcing
mu_- <= 2^{E+1} off the bar face at large r would close the door
outright via Dnvh. (3) A very-high non-bar class with a surviving
lattice point would localize the search for a genuine undercut.
