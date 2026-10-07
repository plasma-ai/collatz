---
name: research/g2_divergence/b2/periodic_itinerary_rigidity_l35/doors/q5_level_m_density_bad_set
desc: |
  Open door (Q5): does any Level-M system have a PROVABLY
  positive-density bad set? The 3n-1 system is conjectured to but
  no proof is known; the class-A relabeling mechanism that makes
  fat bad sets (L49) is unavailable inside Level M. Sign-sensitive
  and open in both directions: any "Level M implies d(B) = 0"
  theorem must consume the +1 beyond the known statistical and
  counting extensions, since it fails for b = -1 if the 3n-1
  conjecture is right.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T21:02:24Z
---

# research/g2_divergence/b2/periodic_itinerary_rigidity_l35/doors/q5_level_m_density_bad_set

[[research/g2_divergence/b2/periodic_itinerary_rigidity_l35/doors/_index|..]]

***

**Status: open** (both directions; a boundary target). Corrected
2026-10-07: the two-track witnesses spend relabeling freedom, not Ax3
slack, and the Tao-grade and backward-package extensions are recorded
as theorems for T and T_minus, not for every j = 1 member.

**The question.** Does any Level-M system have a provably
positive-density bad set (non-reaching-1 set of positive lower
density)? T_minus is the natural candidate -- its bad set is
conjectured to have positive density (its nontrivial cycles are
believed to absorb a positive fraction of starts) -- but no proof is
known, and L33 supplies only infiniteness, not density.

**Why the class witnesses do not answer it.** Class A admits members
with bad-set lower density >= 1/5 and beyond (the two-track family of
L49), but their mechanism is relabeling: a planted attractor absorbs a
track by size-respecting bijection. That spends relabeling freedom, not
Ax3 slack -- the two-track members carry Ax3 with uniform O(1) error at
every depth, as tight as Lemma M (L33). Inside Level M the mechanism is
unavailable because the branches act affinely on the actual integers:
a track such as 5Z+ is not invariant, and orbits are genuine integer
orbits, not relabeled tracks. Nothing of witness grade survives the
passage from class A to Level M.

**Why it is sign-sensitive.** Any theorem "every Level-M system has
d(B) = 0" is false for b = -1 if the 3n-1 density conjecture is right
-- so a proof attempt must consume the offset sign. Moreover T and
T_minus both carry the Tao-grade phase/joint-box extensions as
theorems (L435 (a), which covers every j = 1 member with offset prime
to 3) and the KL-grade backward-counting package exactly (L96, size
threshold 0 at b = +1 and b = -1; j = 1 members with 3 | b admit no
labeling), so neither of those input grades can settle Q5 either
way: whatever decides it must consume the +1 beyond BOTH extensions.
That makes this door a sharp calibration point for the area's
minimal-extra-hypothesis characterization -- the additive channel,
not any counting or statistical grade, is where the answer lives.
