---
name: theory/g0_cycles/L9074_complete_height_target_language
desc: "Free initial height represents every positive same-cell admitted target at level A minus K, without supplying a rank descent."
tags: []
sources: []
id: L9074
statement: |
  Keep the source notation and full-divisor condition of L9073 and put E=A-K.
  Every positive same-cell target f with G|N(f) is represented at level L=E
  by h_i=E-max_j(F_j-S_j)+(F_i-S_i), where F and S are target and source
  prefix totals, including the closing zero difference. The oscillation of
  F_i-S_i is at most E. These canonical heights have maximum E, give an
  integral closed carry, and give a positive carry unless f=e.
  With the additional restriction h_0=L, the represented targets are exactly
  those with 0<=S_i-F_i<=L at every prefix; their language saturates by L=E.
  A proper target in this subclass has N(f)<N(e). At a binary source minimum
  this supplies strict primitive rank(E,b,min x) descent whenever it is ordinary.
  The subclass is not complete for strict targets: source11122222 and
  target11211223 have the same(K,A,D,G)=(8,13,1631,1), smaller target blocks
  and minimum, but no target rotation lies in the subclass. Free height at
  level two represents it. For general sources the exact block charge is
  #{i:e_i=1,h_(i+1)>h_i}-#{i:e_i>1,h_i-h_(i+1)=e_i-1}.
status: proved
tier: 0
depends_on: [L9073]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# theory/g0_cycles/L9074_complete_height_target_language

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9074_complete_height_target_language/_proof|_proof]]: Free initial height represents every positive same-cell admitted target at level A minus K, without supplying a rank descent.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
gives the argument. No independent review or ordinary-source existence theorem
is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|The complete-source carry sketch]]
places this result against the binary and nonbinary ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|The exact evidence account]]
states the input domains, arithmetic, full command, and finite limitations.
The uniform conclusions depend on the displayed mathematical arguments.

**Dependency roles.** [[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 supplies full-divisor transport and the closed-carry converse]].

## Roadmap

The stated result is complete at author standing.
Ordinary binary and nonbinary selection remain open in the linked sketch.
