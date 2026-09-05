---
name: research/wall/chains/direction_b_closure_r5_l245/doors/r6_extension
desc: |
  Walled door: extend the Direction-B closure past r = 5. The
  claim's own mechanism reduced each fixed r to a finite procedure
  (V-table, strip census, floor/spacing/peel closure), and that
  procedure was run and closed at r = 6 by L224 -- the brick is a
  theorem. The live frontier (r >= 7, the missing uniform-in-r
  mechanism) lives on L224's doors, not here.
tags: []
sources: []
status: walled
created: 2026-07-23T20:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/chains/direction_b_closure_r5_l245/doors/r6_extension

[[research/wall/chains/direction_b_closure_r5_l245/doors/_index|..]]

***

**Status: walled** (by theorem: the r = 6 question this door named is
closed by [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]).

**The approach.** At the moment this claim landed, C2'b was open
exactly at r >= 6, and the claim's own Lemma R + Theorem V had
transformed the question at each fixed r into a finite procedure:
build the exact V-table at period 2 3^{r-1} with a prefix cap
justified against V_max; census the strip E <= log2 V_max(r); close
each very-high non-bar class by the sharpened floor, the 2 3^r lattice
spacing, and the complete greedy peel; and if a candidate ever
survived all three, test it by exact cascade at the +1 partner — a
realized survivor would be a certified C2'b counterexample. The door's
work was to run that procedure at the next r.

**The wall.** The procedure ran at r = 6 and closed everything:
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] builds the exact V-table over
Z/486 (all residues witnessed, V_max(6) = 35957), bounds very-highness
at E <= 15, censuses the strip, and closes all five very-high non-bar
windows — 11 lattice candidates, every one peel-certified a non-word;
the cascade branch is never reached. C2'b is thereby a theorem at
q = 3 for all r <= 6, both directions, uncapped. There is nothing left
of this door's question at r = 6, and neither answer was presumed on
the way in: the procedure was run as an honest dichotomy.

**What survives the wall.** The residual moved, it did not vanish:
C2'b at r >= 7 is open exactly, and what is missing is a uniform-in-r
mechanism rather than any single further instance (the per-r procedure
stays cheap; the open part is the infinite union). That frontier —
with the observed trailing-one ladder on inherited census minima as
its first data — is recorded on
[[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|L224's doors]],
where the r = 6 objects that feed it live.
