---
name: research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law
desc: |
  Open door: no closed form or growth law is known for the minimal
  ND_k automaton sizes. The exact k <= 22 sequence stalls at
  non-Beatty levels (near-plateaus 24/25, 111/112, 1581/1582);
  a growth law would quantify survivor-automaton complexity and
  echo, at the class level, the event-automaton stalls recorded on
  the D_k side.
tags: []
sources: []
status: open
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T20:49:53Z
---

# research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law

[[research/models_computation/congruence_covering_partition_l68/doors/_index|..]]

***

**Open.** The exact minimal sizes |ND_k|min for m = 3 are
3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111, 112, 220, 322,
323, 582, 583, 1117, 1581, 1582 (k = 1..22). The sequence
near-stalls at the non-Beatty levels (finite-data): at each of
k = 3, 6, 9, 11, 14, 17, 19, 22 it grows by exactly one, and the only
other unit step is at the Beatty level k = 2; where no new first-dip
family appears, the survivor automaton barely grows.
No closed form or asymptotic growth law is known.

**Why it matters.** A growth law would quantify the complexity of
the survivor presentation as the modulus deepens -- the practical
ceiling on every automaton-based coverage computation over ND_k --
and would turn the observed Beatty rhythm from data into structure.

**Attack sketches.** (i) Relate consecutive minimal sizes across a
non-Beatty level by an explicit state bijection-plus-one (the data
show |ND_{k+1}|min = |ND_k|min + 1 at every non-Beatty level
k + 1 <= 22).
(ii) Transfer-matrix the alive trie quotient along the staircase:
between Beatty levels the drift condition is frozen, so the
hash-consed signature dynamics is autonomous there. (iii) Compare
with the dipped-set state complexity growth cataloged on
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]]'s
side; the survivor and event machines share the staircase clock.
