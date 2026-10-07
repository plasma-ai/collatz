---
name: research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy
desc: |
  Open door: the 10-straggler census. Two targets: (i) the straggler
  set is nonempty at EVERY fixed pure-lattice depth b (measured at
  b <= 5) -- established as L152 (proved, tier 0) by a u0 = 5
  witness pair at each depth, a shape this door did not propose;
  (ii) census constancy, the open target -- the 10 states of the one
  joint census over three x ranges, conjectured to recur at new
  ranges. The sharpest kill-or-confirm numerical target the
  transition system leaves: a range where the census changes kills
  the constancy reading.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:31:03Z
---

# research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy

[[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/_index|..]]

***

**Status: open** (nothing on the claim page depends on it; clause (c)
asserts only the measured ranges).

**The object.** The measured coarsening ladder leaves exactly 10
colliding states of 1251 under (u mod 27, T, kappa, B_2), and the
same 10 states -- same (u mod 27, T, kappa) groups, same witness
pairs -- at every measured pure-lattice depth b <= 5. The census is
one run keyed jointly across the three ranges
x in {10^6, 10^6 + 1234, 2 10^6 + 1} (1,167,024 nodes), so some
witness pairs are cross-range; no per-range census is recorded. Two
distinct targets hide in that constancy.

**Target (i): nonemptiness for every b.** Prove the straggler set is
nonempty for EVERY fixed pure-lattice depth b, turning the measured
no-decay into a theorem and the claim's bounded-summary conjecture
into a proved impossibility for the pure-lattice family. The
identified argument shape: a realization statement -- density of
{log_2 u mod 1} against the affine band between a cut (*) and its
pure-lattice shadow (the band has width ~ 2^(j-i-K) at scale K,
positive at every fixed b), plus a pigeonhole producing two units in
the band with matching keys. This target was later established as
its own claim (L152, straggler nonemptiness) by a different shape --
one unit u0 = 5 at two x values of equal scale K -- which extends
this page and is not part of it; the door records the shape because
it is the claim's own named open item.

**Target (ii): census constancy proper.** The count 10, the state
identities, and the witness structure are unchanged at every measured
lattice depth, on the one measured range family. Is the census
literally CONSTANT -- same 10 states for every range family of this
shape -- or does it drift at scales not yet measured? This is the
sharpest single numerical target the transition system leaves: it is
cheap to attack (any census run at a new range either reproduces the
10 states or does not), every outcome is informative, and a proved
constancy statement would be a strong rigidity input for the
substitution-presentation door (a constant straggler set is exactly
the kind of finite invariant a self-similar presentation would
explain). Attack shapes recorded against it: grade the census by the
two-generation structure (the deeper filtration data), re-implement
the census independently and compare, and probe adjacent-x families at
matching scale K systematically rather than at three fixed ranges.

**Second implementation note.** The claim's own evidence harness
(L133's `evidence/main.py`) was written fresh from the claim's
definitions and reproduces the count, the groups, the depth
persistence, the signature nuance, and the witness pairs exactly;
the reviewer's forward-built census retained under L133's
`evidence/verify/` reproduces the ladder by an independent route.
The door's remaining content is new RANGES and new GRADINGS, not
re-verification of the recorded ones.
