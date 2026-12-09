---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads
desc: |
  Leads of L573 (all obstructions): corner conductor Delta has no prime in
  accessible cyclotomic families; x-free identity b_A - S = Delta reduces
  fixed-divisor closure to counting against admissible completions,
  failing at all depths; structural omission target is closed in both
  frames (refuted on words, corner kill on points). Surviving shapes:
  another prime factor of Delta (only p = 17218217 below 1e11) or a demand
  modulo Delta itself.
tags: []
sources: []
created: 2026-07-30T10:05:00Z
updated: 2026-12-09T05:58:09Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/_index|..]]

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/conductor_cyclotomic_barrenness/_index|conductor_cyclotomic_barrenness/]]: Open lead (obstruction): the corner conductor Delta = 2^A - 3^K has NO
prime in any accessible cyclotomic family -- exact modexp-gcd
negatives close the 3-side family below 1.2e17, the 2-side families,
and doubly-small-order pairs to 1200 -- the cheap half of the
corner_window larger-conductor reopening lane is closed for
residue-shaped instruments. Folded in: the power-residue forced-class
law -- conductor scarcity is FORCED and future hunts sieve in the
forced classes. Lead language.

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/_index|fixed_conductor_class_demands/]]: Lead (obstruction): any fixed p | Delta forces an x-free corner demand
(b_A - S = Delta identically, so S == b_A == 0 mod d for d | Delta),
giving only counting against admissible completions, which fails at all
depths: p = 17218217 is Delta's sole prime factor below 2e8, an
L575-admissible 2^28 family surjects onto Z/p, crossover at k ~ 48.3.
Its surviving structural-omission shape is closed in both frames by
structural_omission_reduction.

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/_index|structural_omission_reduction/]]: Lead (obstruction): the structural omission lemma posed as reopening
condition 1 is closed in both frames. Word frame: refuted by witness
-- a 2^28-word family passing every word-grade predicate surjects
onto Z/p. Point frame: on candidate-realizable corner-window orbits
the demand p | b_A is EQUIVALENT to exact closure, so the lemma is
the corner kill itself, not a weaker integrality layer. The missing
bits are closure's 2nd/3rd p-adic digits -- pair conditions, not
class predicates.

***

Leads of L573, all obstructions. conductor_cyclotomic_barrenness closes
the cheap half of the larger-conductor reopening lane;
fixed_conductor_class_demands shows every fixed-divisor closure demand
is x-free and reduces to counting that fails at every depth;
structural_omission_reduction closes the posed omission lemma in both
frames. The surviving shapes are the fence's other reopening
conditions: one more prime factor of Delta (p = 17218217 is the only
one below 1e11) or a demand modulo Delta itself, the full integrality
condition.
