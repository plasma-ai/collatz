---
name: theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction
desc: "Two expanding seven-bit blocks force exponential fixed-source diagonal growth, defeat uniformly comparable local corrections, and exclude periodic block tails."
tags: []
sources: []
id: L10436
statement: |
  For positive shortcut T let M0=1101110, M1=1110110 and A=243/128.
  For an integer k>=1, if one positive integer m has k consecutive such parity blocks, then
  m+(251/115)(1-A^{-k})<=theta_{7k}(m)<=m+(287/115)(1-A^{-k}),
  and h_{7k}(m)^2>=A^{k/2}/(m+287/115)^2.
  Every nonempty finite block word has an ordinary canonical realizer m=2 mod3
  with 0<m<3*128^k; these realizers satisfy m>=3 and
  h_{7k}(m)^2/h_0(m)^2>=A^{k/2}/4.
  Hence no correction uniformly comparable above and below to h^2,
  with source-independent positive constants, can have uniform polynomial
  amplification in block count on all such finite words.
  Their input states have v2(x+1)<=3. No eventually periodic infinite
  concatenation of M0,M1 is the parity word of a positive integer.
  An arbitrary infinite concatenation on one fixed positive source would
  violate the STP and STA bounds of L10433 at a fixed cut containing its
  first odd output. The nonperiodic exclusion remains conditional.
status: proved
tier: 0
depends_on: [L10432, L10433]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:57:24Z
---

# theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction/_proof|_proof]]: Two expanding seven-bit blocks force exponential fixed-source diagonal growth, defeat uniformly comparable local corrections, and exclude periodic block tails.

***

This makes the binary-block obligation explicit and bounds the scope of a local corrector. It does not prove that a nonperiodic infinite block word has no positive integer source.

**Dependency roles.** [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432 supplies the literal fixed-cut recurrence and diagonal]]; [[theory/models_computation/pair_trace/L10433_source_time_energy_consumer/_index|L10433 supplies the consequences of STP and STA]].

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
