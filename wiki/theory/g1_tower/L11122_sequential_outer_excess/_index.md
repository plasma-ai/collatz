---
name: theory/g1_tower/L11122_sequential_outer_excess
desc: Sequential causal block factors accumulate an exact Jensen excess, grow exponentially on the native cycle, and admit a global retuning whose price is the still-unbounded graph mass.
tags: []
sources: []
id: L11122
statement: |
  In the complete-head setting and notation of L11121, let G_D,j and
  G_V,j be the positive-at-zero time outer factors of D_j and
  V_j=1+|Z_(h_(j+1))|^2. Starting with H_0=1, define
  H_(j+1)=H_j exp((integral kappa_j)/2) G_D,j/G_V,j.
  Each H_J has integrated initial log modulus zero. If
  S_J=sum_(j<J)delta_j and M_J=integral log(1+|Z_(h_J)|^2),
  its complete energy satisfies
  log E_J=M_J+Gamma_J, where
  Gamma_J=log integral exp(S_J)-integral S_J>=0.
  On the actual shortcut cycle beginning at 1, at cuts 2J,
  liminf_(J->infinity) Gamma_J/J>0, although M_(2J)<=log 6.
  A further time outer factor with squared boundary modulus
  exp(integral S_J-S_J) preserves the normalization and reduces
  the complete energy exactly to exp(M_J).
status: proved
tier: 0
depends_on: [L11121]
created: 2026-10-29T03:30:52Z
updated: 2026-10-29T03:30:52Z
---

# theory/g1_tower/L11122_sequential_outer_excess

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11122_sequential_outer_excess/_proof|_proof]]: Exact telescoping identifies the excess, and a continuous rotation average proves its positive asymptotic rate on the two-cycle.

***

The [proof](_proof.md) is an all-level failure of one specified recursive
construction on an actual bounded orbit. It is not a failure of every
normalized multiplier. The global repair removes its excess but leaves the
original logarithmic-mass supplier open.

**Dependency role.**
[[theory/g1_tower/L11121_full_phase_harmonic_tail/_index|L11121 supplies the exact block weight identity and parameter-Hardy normalization]].
No H1 estimate or external arithmetic theorem is assumed.

**Standing and verification.** Author-recorded, tier zero. The exponential
failure is proved analytically, not inferred from simulation.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/evidence/_index|The finite evidence]]
checks full polynomial energies and the periodic controls; it does not
replace the infinite argument.

## Roadmap

The construction, failure, and stated repair are complete.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/_index|The remaining signed-mean estimate]]
must bound the repaired price from H1 at the same original integer.
