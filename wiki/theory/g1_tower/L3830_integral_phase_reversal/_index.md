---
name: theory/g1_tower/L3830_integral_phase_reversal
desc: Globally pd finite positive-integer windows with arbitrarily deep checkpoints and tied or reversed normalized toll phases.
tags: []
sources: []
id: L3830
statement: |
  For every D>=6 divisible by three and s>=0, set g=2*3^(D+s-1)
  and d=(2g+D)/3. The least positive shortcut parity realizer of
  1^D 0 1^D 0^g 1^d 0 has consecutive canonical pd anchors at
  0,D+1,2D+1+g, with depths D,D,d and positive exit clearances
  3D-2,D. These anchors are pd against the entire future orbit,
  and every pd position before the third anchor has depth at least
  ceil(D/5). The two complete positive tolls are 1 and 2^g-1.
  Their raw ternary phases in the exit-bank prefix identity are
  D+d,d, whereas their actual ternary valuations are D+d,D+d+s.
  Thus extracting smooth coefficient content need not preserve
  strict phase order, even on arbitrarily deep finite integral windows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:51:15Z
---

# theory/g1_tower/L3830_integral_phase_reversal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3830_integral_phase_reversal/_proof|_proof]]: A parity-cylinder construction and a uniform future height fence prove the finite phase reversal family.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) treats all
parameters. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/_index|finite evidence]]
regenerates four positive integers and checks every prescribed parity,
the full toll identities, and the global future fence.

Here the shortcut is odd x maps to (3x+1)/2, even x to x/2. Write
d_t=v2(x_t+1) and score(t)=3d_t-2t. A position is pd when its score is
at least every later score. A canonical pd anchor is a pd position
starting a maximal odd run. These conventions agree with the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion and depth analysis]].

The parameters select different finite positive integers. This is not an
infinite H1 orbit or a refutation of L527. It refutes only the proposed
implication from decreasing raw phases to decreasing normalized phases.
The
[[theory/g1_tower/L3831_paid_toll_normalization/_index|paid block normalization]]
repairs that implication by retaining the whole coefficient budget.

## Roadmap

The stated finite family is proved at author standing. Its role and the
remaining capacity question are developed in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|paid phase reassignment sketch]].
