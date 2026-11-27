---
name: theory/g0_cycles/L2363_common_exchange_first_exit
desc: "A common-reversal exchange supplies an eligible common exit or a doubled terminal event; held SD families reset intervening reversals."
tags: []
sources: []
id: L2363
statement: |
  In the forcing-one setting of L2362, every exchange group, at its
  actual constant mean denominator d_j dividing the original d dividing
  2^H-1, contains a crossing seed with 0<3v<d_j. Following it gives
  either a first common reversal whose input magnitude lies in S(d_j),
  valuation exceeds H and positive odd output s has 3s>=d_j, or a
  terminal event in S(d_j) of valuation at least 2H+2. If every intervening
  seed-to-common-reversal normal prefix belongs to a proved SD family
  of L2334, each common reversal instead resets to a small seed and the
  terminal alternative follows, through arbitrarily many such reversals.
  The group is then impossible when its final seed-to-terminal prefix
  is all ones, or has exactly one nonunit letter and
  d_j^64<=2^(50H+35), by L2360. No coverage of arbitrary prefixes or
  eligible-output condition on the terminal event is asserted.
status: proved
tier: 0
depends_on: ["L2362", "L2334", "L2360"]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:05:28Z
---

# theory/g0_cycles/L2363_common_exchange_first_exit

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2363_common_exchange_first_exit/_proof|_proof]]: A finite first-exit argument treats common reversals and transfers the held SD prefix classes.

***

**Significance.** L2362 supplies the actual exchange and clocks; L2334 supplies the specified SD comparisons; L2360 excludes the covered terminal core. Both original ordinary rows and their sum remain unchanged.

**Dependency roles.** [[theory/g0_cycles/L2362_all_repetition_pair_exchange/_index|L2362 supplies the actual exchange and group clocks]].
[[theory/g0_cycles/L2334_uniform_seed_return_families/_index|L2334 supplies only its stated SD prefix families]].
[[theory/g0_cycles/L2360_one_exceptional_letter_bound/_index|L2360 excludes the stated one-exceptional terminal core]].


**Standing.** Author-recorded, tier 0. No independent verification and no solution of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/_index|The evidence contract distinguishes exact source checks, finite certificates and the written uniform arguments]].

## Roadmap

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/_index|The complete-source argument retains the remaining arbitrary-prefix and full-conductor gaps]].
Primitive-sum actual-difference-conditioned cancellation remains separate.
