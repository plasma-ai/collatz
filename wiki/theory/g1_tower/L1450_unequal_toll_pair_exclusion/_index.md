---
name: theory/g1_tower/L1450_unequal_toll_pair_exclusion
desc: |
  The fixed-gap schedule d_next = ceil(6d/5), g = ceil(3d/10)
  has no nonnegative integer realizer. An unequal-toll determinant
  forces saturation in every adjacent pair from depth 500; exact carry
  control makes the resulting seed lower bounds diverge.
tags: []
sources: []
id: L1450
statement: |
  For every integer d_0 >= 1, define d_(i+1) = ceil(6d_i/5),
  g_i = ceil(3d_i/10), and the Boolean word
  W = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ... .
  Put r_i = [(1-2^(g_i)) 3^(-d_i)]_(2^(g_i+d_(i+1))),
  with brackets denoting the least nonnegative residue. For every i
  with d_i >= 500, at least one of
  r_i >= 2^ceil(d_i/2) and r_(i+1) >= 2^ceil(d_(i+1)/2) holds.
  No nonnegative integer realizes W as its shortcut-T parity word.
  Its least nonnegative prefix realizers R_N tend to infinity.
  Moreover W satisfies DIV*, and its positional pd depths tend to
  infinity with pd anchors recurring: if a_t is the remaining length
  of the one-run at t, a position t is pd when
  3a_t-2t >= 3a_s-2s for all s >= t. DIV* means
  P_N(1+S_N) -> infinity, where P_N=3^(O_N)/2^N,
  O_N counts ones before N, and
  S_N=sum_(k<N) W_k 2^k 3^(-O_(k+1)). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:11:30Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L1450_unequal_toll_pair_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_proof|_proof]]: An unequal-Mersenne-toll determinant, its exact no-wrap and gcd
estimates, and the carry-preserving composition excluding the
fixed-gap schedule while proving its DIV* and TENDING properties.

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence/_index|evidence/]]: Exact finite checks of the unequal-toll determinant, its gcd floor,
the fixed-gap schedule's boundary estimates and prefix transfer,
and reset identities on the cyclic comparison maps.

***

**Standing.** Proved, tier 0: author-recorded. The argument is elementary
and self-contained; its finite checks are not independent verification.

**Significance.** This excludes the fixed-gap schedule usually denoted
`w_R`, including its starting depth 8. The
[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|saturation-first construction]]
uses a selector between two alternative gaps. Here the determinant retains
the two actual, possibly unequal, Mersenne tolls. Their gcd and their small
3-primary parts supply the missing divisibility bound.

The [proof](_proof.md) establishes the pair estimate, all carry bounds, the
integer-realizer exclusion and the word's DIV*/TENDING assertions. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|adaptive-carry argument]]
states the exact additional window-selection obligation for general H1 words.
This result leaves the full L527 target open.

**Area frame.** The [[theory/g1_tower/_index|g1_tower area]] studies the
integer-realizer obstruction for the tending-depth horn. L577 and L601 provide
context for its pd and word vocabulary; their theorems are not premises of
the proof here.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence/main.py
```

The evidence checks unequal-toll determinants, exact boundary inequalities,
finite realizers, and the cyclic controls. The infinite assertions follow
from the written proof.

## Roadmap

No mathematical gap remains in the stated schedule theorem. Independent
whole-statement scrutiny remains separate from its author standing. General
orbit-selected windows need the supplier described in the linked research.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|A report beside the tower-kill door for cycles extends display (1) of the proof to any two circuits of one orbit, to powers, to blocks of circuits and to the maps 3x + q]];
it is not derived there, and no second reader has read it.
