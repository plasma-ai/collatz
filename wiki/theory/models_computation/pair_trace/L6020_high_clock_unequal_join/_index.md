---
name: theory/models_computation/pair_trace/L6020_high_clock_unequal_join
desc: "A fully guarded unequal-count head gives gain nine quarters on every positive multiple of nine whose initial word is an odd run of length at least four followed by two even steps."
tags: []
sources: []
id: L6020
statement: |
  For the positive shortcut 3x+1 map T, let k>=4 be an integer and n be a
  positive integer divisible by 9 with actual initial parity word
  w=1^k00. Put N=k+2 and x=T^N(n). Then z=(4n-9)/9 is a
  positive integer smaller than n, its actual initial word is
  v=110 1^(k-1)01 of length M=k+4 and odd count P=k+2,
  and T^M(z)=x. Every prefix of w and v has clock at least one,
  and the relative clock of v to w is 9/4. Such n exist for
  every k>=4, and the original clocks 3^k/2^(k+2) are unbounded.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:18:00Z
---

# theory/models_computation/pair_trace/L6020_high_clock_unequal_join

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_proof|_proof]]: Exact word carries, the incoming modulus nine, and prefix clock bounds prove the unequal-count join family.

[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/evidence/_index|evidence/]]: Exact unequal-count head family and its incoming and multiplier-five guard controls.

***

The [proof](_proof.md) constructs one smaller positive integer source,
checks its whole incoming conductor, and proves that both displayed
paths are noncontracting at every prefix. The original clock is
unbounded across the family. No uniform horizon for one fixed source
is asserted.

## Verification

Author-recorded, tier 0; no independent review or Lean proof.
The [evidence](evidence/_index.md)
replays 24 instances, rejects adjacent binary lifts that fail the
incoming modulus, and checks the multiplier-five obstruction.
Run its documented command from the repository root.

## Roadmap

The stated family is proved. Selecting a corresponding head for an
arbitrary fixed source remains open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/_index|joint-return construction]].
This is a composition of elementary heads, not a classification of
all joins or a claim of novelty.
