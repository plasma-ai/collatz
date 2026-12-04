---
name: theory/g0_cycles/L2373_complete_primitive_sum_transport_descent
desc: "A complete same-forcing primitive-sum descent and its uniform odd-flag family, with the actual-height failure explicit."
tags: []
sources: []
id: L2373
statement: |
  Let H=4 and let f be the minimum odd forcing of the retained complete
  source specified below. The explicit transported words in _proof.md
  have common block length 326 and total 517. They give ordinary cycles
  at this same f with primitive literal period 1304 and primitive normalized
  sum period 652. A source with 21 reversals has maximum strictly between
  100736f and 100737f. The target has 27 admissible high positions; every
  odd subset gives an ordinary cycle of the same primitive period, all
  phases exceeding 67f and maximum less than 63478f. In particular the
  specified 21-flag target has maximum between 29368f and 29369f and
  minimum between 74f and 75f. Both specified sums fail to fold at the
  same forcing, with denominator 17. The specified target's normalized difference
  denominator has 1033 bits and does not divide 15. This is a changed-
  forcing operation and does not supply a forcing-one source or E_min
  exclusion.
status: proved
tier: 0
depends_on: [L2372, L2368]
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:27:13Z
---

# theory/g0_cycles/L2373_complete_primitive_sum_transport_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_proof|_proof]]: Exact argument and scope for L2373.

***

## Exact source and forcing

The reference input is the record `active_sum_and_difference` in
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/assets/complete_sources.json`.
It supplies a complete gamma of length 326,total 517 and its reversal set
on gamma squared. Define f as the least common multiple of the reduced
denominators of the two initial inverse phases at forcing one, as in
L2368. This is the record's 463-digit odd integer. Thus neither a search
output nor a success receipt defines f. The proof specifies every new word
and flag set; the evidence reconstructs the reference source and the two
new sources from these exact inputs.

**Dependency roles.** [[theory/g0_cycles/L2372_word_realized_plus_factor_transport/_index|L2372 supplies complete plus-factor cancellation and the two remaining conductor conditions]], and
[[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 supplies the full ordinary inverse-grid criterion]].

**Scope.** The primitive sum condition is verified on the original source
of this descent, so the construction does not borrow a second repeated
row. Its special clocks and changed forcing do not provide a construction
for an arbitrary primitive source. The inherited E_min obligations remain
open, including actual d|2^H-1.


**Standing.** Author-recorded, tier 0. No independent verification or exclusion
of E_min is asserted.

**How to verify.** Read the argument in `_proof.md` and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/_index|The evidence contract distinguishes exact constructions from bounded searches]].

## Roadmap

The stated result has no remaining mathematical obligation. A source-conditioned
forcing-one construction remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/_index|the complete-word continuation]].
