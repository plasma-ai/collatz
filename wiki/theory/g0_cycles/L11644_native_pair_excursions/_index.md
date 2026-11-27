---
name: theory/g0_cycles/L11644_native_pair_excursions
desc: "Plus-linked native half sources show that pair descents can require larger target maxima and transients longer than four source periods."
tags: []
sources: []
id: L11644
statement: |
  For T_d(x)=(3x+d)/2^v2(3x+d), rank an actual positive primitive
  odd cycle by (K,M), its period and maximum. Reject only the
  distinguished fixed cycle x=d. There exists a primitive native
  plus-linked equal-half source with d=24917, counts (40,64),
  minimum 95915 and maximum 6942865. All its 768 distinct seeds
  oddpart(x_i+x_j), i<j, close. Exactly 13 reach a smaller-rank
  nontrivial cycle, all of period 20; none reaches a nontrivial
  cycle with smaller maximum. There also exists such a source
  with d=14303, counts (34,54), minimum 635969 and maximum
  18212155. Among its 552 distinct pair seeds, the least time of a
  first repeat certifying a smaller-rank nontrivial cycle is 168:
  seed 1655723 has transient 151 and target period 17, clock 27,
  maximum 6435619. Both source words and exact replay inputs are
  specified in the proof. These are native statements, not
  counterexamples to an ordinary unit-forcing supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:56:06Z
updated: 2026-10-29T03:56:06Z
---

# theory/g0_cycles/L11644_native_pair_excursions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11644_native_pair_excursions/_proof|_proof]]: Complete source words, native half admission and exhaustive pair-return certificates for the two excursion controls.

***

**Standing.** Author-recorded exact finite result, tier 0. The
[[theory/g0_cycles/L11644_native_pair_excursions/_proof|proof and complete pair replay]]
retain both source words and the computation-to-claim bridge. No independent
review or Lean warrant is claimed.

The [[research/g0_cycles/nonaffine_words/source_coupling/native_excursions|native supplier repairs]]
explain why a forward height trap, maximum-first rank and a one-source-period
time bound do not cover the stated native half domain. Both examples still
have a successful pair descent in the original period-first rank.

**Verification.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/main.py`.
Its native-controls component reconstructs these words and exhausts the
pair banks without reading cached outcomes.

## Roadmap

The finite claim is complete at author standing. Uniform native and ordinary
pair-supplier coverage remain open; these examples do not refute them.
