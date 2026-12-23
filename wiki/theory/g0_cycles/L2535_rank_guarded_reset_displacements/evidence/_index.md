---
name: theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence
desc: "Exact cyclic identities, joint modular counts, height certificates and full literal returns for retained reset displacements."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-22T21:08:03Z
---

# theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence

[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|..]]

[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/main.py`.
The checks remain active with `python -O`.

The checker verifies the exact centered carry identity, cyclic forcing
comparison, joint conductor condition and peak bound for all valid
displacements in $\{0,1,2,3\}^N$ on positive source lists of length
one through three with run lengths one through three. On those same
sources it compares the modular transfer recurrence with independent
complete enumeration in the binary and three-choice windows.

The asset `assets/sources.json` retains 109 explicit singular primitive
source run lists. These are selected finite controls, not an exhaustive
source census. It counts all binary displacements for each; 21 counts
vanish. For each of those 21 it counts every height-allowed vector
with entries zero, one or two and checks a full literal witness.
All 21 counts are positive. No retained source has G=D.

The high-floor guard has coprime primitive totals (94,149), full
G=215663, zero binary count and exactly 54 height-guarded three-choice
vectors. The witness is reconstructed and all its edges, conductor
divisibility and original maximum comparison are checked directly.

A separate pair of small controls tests why the joint modulus and
original rank are necessary. Binary rotations on the (18,30) source
with G=35 have counts 20, 7 and zero modulo 5, 7 and 35. For the
(22,38) source with G=343, all local rotations give five closures
and no lower original rank; all 319770 placements of eight threes
give 1188 closures and 330 lower ranks. The
[[research/g0_cycles/higher_support_literal_descent/joint_placements|analysis]]
states these families and their limits.

The ordinary signed, multiplier-five and offset-59 controls are
reconstructed with their native forcing and multiplier. These checks
do not turn rational finite counts into an ordinary-source existence
theorem. The [[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_proof|conditional proof]]
applies whenever a solution exists. The
[[theory/g0_cycles/L2536_height_guarded_placement_count/_refutation|two zero counts in L2536]]
come from other rational sources.
