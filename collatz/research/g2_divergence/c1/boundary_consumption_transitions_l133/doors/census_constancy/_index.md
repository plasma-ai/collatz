---
name: research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy
desc: |
  Open door: the 10-straggler census. Two targets: (i) prove the
  straggler set is nonempty for EVERY fixed pure-lattice depth b
  (measured constant at b <= 5); (ii) census constancy -- the same
  10 states in every measured range, conjectured constant in
  general. The sharpest kill-or-confirm numerical target the
  transition system leaves: a range where the census changes kills
  the constancy reading; a proved realization argument confirms (i).
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy

[[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/_index|..]]

***

**Status: open** (nothing on the claim page depends on it; clause (c)
asserts only the measured ranges).

**The object.** The measured coarsening ladder leaves exactly 10
colliding states of 1251 under (u mod 27, T, kappa, B_2), and the
same 10 states -- same (u mod 27, T, kappa) groups, same witness
pairs -- at every measured pure-lattice depth b <= 5 and in every
measured range. Two distinct targets hide in that constancy.

**Target (i): nonemptiness for every b.** Prove the straggler set is
nonempty for EVERY fixed pure-lattice depth b, turning the measured
no-decay into a theorem and the claim's bounded-summary conjecture
into a proved impossibility for the pure-lattice family. The
identified argument shape: a realization statement -- density of
{log_2 u mod 1} against the affine band between a cut (*) and its
pure-lattice shadow (the band has width ~ 2^(j-i-K) at scale K,
positive at every fixed b), plus a pigeonhole producing two units in
the band with matching keys. This target was later established as
its own claim (L152, straggler nonemptiness), which extends this
page and is not part of it; the door records the shape because it is
the claim's own named open item.

**Target (ii): census constancy proper.** The count 10, the state
identities, and the witness structure are unchanged in every
measured range. Is the census literally CONSTANT -- same 10 states
for every range family of this shape -- or does it drift at scales
not yet measured? This is the sharpest single numerical target the
transition system leaves: it is cheap to attack (any census run at a
new range either reproduces the 10 states or does not), every
outcome is informative, and a proved constancy statement would be a
strong rigidity input for the substitution-presentation door (a
constant straggler set is exactly the kind of finite invariant a
self-similar presentation would explain). Attack shapes recorded
against it: grade the census by the two-generation structure (the
deeper filtration data), re-implement the census independently and
compare, and probe adjacent-x families at matching scale K
systematically rather than at three fixed ranges.

**Second implementation note.** This page's own evidence harness is
already an independent second implementation of the census: it was
written fresh from the claim's definitions and reproduces the count,
the groups, the depth persistence, the signature nuance, and the
witness pairs exactly. The door's remaining content is new RANGES
and new GRADINGS, not re-verification of the recorded ones.
