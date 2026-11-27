---
name: theory/g0_cycles/L2183_pair_and_rank_packing_obstructions
desc: >-
  L2183: a 17-state rational unit cycle passes every two-prime pair test;
  a 15601-state cycle passes every four-value test on its twelve least
  ranks. Larger four-value tests reject both rational configurations.
tags: []
sources: []
id: L2183
statement: >-
  For a positive exponent word e of length K and total E, put
  D=2^E-3^K and let N_i be its rotation numerators, so that
  3N_i+D=2^(e_i)N_(i+1). Let core(t) remove all factors of two and
  three from the absolute value of a nonzero integer t. The word
  (1,1,1,1,1,1,2,1,2,2,6,2,1,1,1,1,2) gives 17 distinct rational
  states N_i/D>1 with reduced common denominator D=5077565, and
  min_(i<j) core(N_i-N_j)=5496433>D. Yet the combination
  N_13+N_15-N_12-N_0 has core/D=606467/1015513<1. The second word
  retained as prefix_fixture in evidence/assets/packing.json has
  K=15601, E=24727, distinct positive nonintegral states N_i/D>1,
  and core(N_i+N_j-N_k-N_l)>=D for every nonzero such sum with all
  four ranks among its twelve least values, allowing repeated ranks.
  Its retained four-value combination from its twenty-four least ranks
  instead has nonzero core below D.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T00:09:20Z
---

# theory/g0_cycles/L2183_pair_and_rank_packing_obstructions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_proof|_proof]]: Derives the necessary integer two-prime test and specifies complete finite checks for the pairwise and twelve-rank counterexamples and their repairs.

[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence/_index|evidence/]]: Exact finite reconstruction of both packing counterexamples, their stronger tuple witnesses, 65 calibration words and six integer controls.

***

The [argument](_proof.md) and exact
[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence/_index|finite evidence]]
separate pairwise packing, a fixed rank prefix, and a larger shared-value
test. All states at an incoming and outgoing row are the same rational
value. Ordinary integer integrality is the deliberately missing condition.

**Standing.** Author-recorded finite result, tier 0. No independent review
or proof of L526 is claimed. The complete input words and rejecting tuples
are retained; the evidence reconstructs their values and verifies every
asserted finite clause. The second example refutes a twelve-rank selector,
not every fixed rank bound, all four-value certificates, or adaptive ranks.

The [[research/g0_cycles/shared_integer_values/certificate_limits|certificate
analysis]] retains the whole-target implication and the unresolved uniform
selection step. The same evidence checks four-value certificates for 65
retained pairwise ghosts, without claiming an exhaustive census.

## Roadmap

The two finite obstructions and their repairs are complete at author
standing. A uniform adaptive selection theorem remains open; neither
failure of the smaller tests nor success of the larger finite tests decides it.

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_index|L2184]]
gives a separate uniform obstruction for every fixed rank prefix and
finite coefficient family, together with an explicit adaptive repair
of that family. It leaves the same unrestricted selection question open.
