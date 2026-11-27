---
name: theory/g1_tower/L3904_equal_odd_bank_prefix_transport
desc: Exact earlier-prefix transport of equal-odd inverse cuts retains dyadic offsets and every ternary guard.
tags: []
sources: []
id: L3904
statement: |
  For shortcut T in Y=x+1 coordinates, let w have t letters and
  s>=1 odds, and let a be a legal inverse
  cut stopped at its s-th odd step. Write len(a)=t+j and
  F_a^(-1)F_w(Y)=2^j Y+b. The offset b is dyadic, and is integral
  when j>=0. Prepending an original even transports the bank to
  (j-1,b+2^(j-1)). Prepending an original odd extends this cut by the banks
  (j+a0,[2^(a0+1)b-2*(2^a0-1)]/3), for a0>=0, whose new offset is
  dyadic. Every new first-(s+1)-odd cut arises this way from an old cut.
  For integral b, a0 must be even at b=0 mod 3, odd at
  b=2 mod 3, and no a0 works at b=1 mod 3. Transport through an
  arbitrary earlier prefix is complete by applying these rules from
  right to left. For a final cap j<=J, an intermediate cap J plus
  the number of unprocessed original even letters is complete.
status: proved
tier: 0
depends_on: [L3903]
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T23:10:57Z
---

# theory/g1_tower/L3904_equal_odd_bank_prefix_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_proof|_proof]]: Proof of the exact statement and its scope for ordinary positive sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
is not independently reviewed or formally verified.

The transported object includes its full offset and original price.
Its completeness is at the stated matched odd count. To cover heads
with fewer odds than the original word, stop at every matching cut as
in the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/all_cuts|full partition]].
The failed branch and its successful replacement show that a single seed
need not survive a window, while a growing family can do so. They do not
prove survival or contraction across arbitrarily many H1 windows.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing-bank construction]] explains how this
statement enters the whole-source descent sketch. Its
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/_index|finite evidence]] checks the displayed
identities and controls; the proof supplies the quantified statement.

## Roadmap

The stated result is closed at author standing. The construction still
needs a fully integral, paid head on the same hypothetical H1 source.
No occurrence theorem or solution of L527 is claimed.
