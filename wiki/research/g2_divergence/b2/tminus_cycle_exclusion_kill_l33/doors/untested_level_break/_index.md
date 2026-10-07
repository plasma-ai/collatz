---
name: research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/doors/untested_level_break
desc: |
  Walled door: refute Lemma M by hunting a word-count break at
  depths or levels beyond the machine-checked range -- large k,
  j >= 2 with exotic offset tables, or (Nd) images colliding mod 2^j.
  Walled by the proof's structure: the 2^j count is an induction
  uniform in k and j whose only hypothesis is (Nd), and the
  degenerate control ((Nd) images colliding mod 4) confirms the break
  happens exactly where (Nd) fails -- the hypothesis is sharp, not
  slack.
tags: []
sources: []
status: walled
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:31:13Z
---

# research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/doors/untested_level_break

[[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/doors/_index|..]]

***

**Status: walled** (by the proof's own induction -- the brick is
[_proof.md](../../../../../../theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_proof.md), a theorem; the sweep is corroboration).

**The approach.** Lemma M's machine evidence checks the uniform
word count exhaustively only at small depths (k <= 9) and small levels
(j <= 3). A refuter conjectures the theorem is an artifact of the
tested range and hunts a break: a depth where some word is realized by
more (or fewer) than 2^j residue classes, an offset table at j >= 2
where the count skews, or a well-defined system whose (Nd) images
collide mod 2^j.

**The wall.** The count is not an empirical pattern but an induction
(_proof.md Step 3) whose inductive step consumes exactly one fact: each
parity branch of the level map tau_m is a bijection (Step 2), which
holds for every m >= j simultaneously -- same-offset pairs separate
because 3 is odd, different-offset pairs separate by (Nd). Nothing in
the argument is depth- or level-specific, so there is no untested
regime. The only genuine breaking point is (Nd) itself, and the
degenerate control in `evidence/main.py` (j = 2, offsets b(1) = 1,
b(3) = 3, distinct mod 4, whose (Nd) images mod 4 are 2, 2, 0, 0 on
the odd residues 1, 3, 5, 7 mod 8) realizes it: the uniform count fails
already at small depth. The hypothesis is exactly the wall's edge --
remove it and the theorem is false, keep it and the induction closes
every level.

**What survives the wall.** The degenerate control is retained as a
permanent evidence leg (the scanner can find breaks -- emptiness on
(Nd) systems is a finding, not blindness), and the sharp role of (Nd)
is the design input for any future mixed-offset classification at
j >= 2: the class boundary of Level M is exactly the injectivity of
the offset-twisted halving on odd residues.
