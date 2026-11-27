---
name: theory/g2_divergence/L4847_signed_coherent_lift_comparison
title: "A wrong-sign coherent lift comparison on original sources"
desc: "The coherent lift correction can be negative: source9 has a certified wrong sign at lambda1/4, and source27 supplies a weak-scale witness with every packet present."
tags: []
sources: []
id: L4847
statement: |
  Use the coherent lift comparison L_(N,lambda) of L4846.
  For the positive shortcut ternary source9 at N6, the original states
  are(9,14,7,11,17,26), the terminal is13, and
  W_(1/4)(|F_6|^2)-L_(6,1/4)>1/600.
  The cut is full pd of depth1, distinct, beyond the binary horizon,
  and has o=4,e=2 with10o>17e and lambda N=3/2.
  Its exact moments are A_2=B_2=66,A_3=1014,B_3=996; at lambda4^-6
  the same difference is at least4653/35184372088832>0.
  Source27 at N26 is a distinct beyond-horizon full-pd cut of depth3
  with packet counts o=18,p=7,q=1, A_2=B_2=1326,
  A_3=105218,B_3=99476. At lambda4^-8 its difference is at least
  38147543/2305843009213693952>0.
  Thus a favorable local lift correction is false, including the proposed
  restriction lambda N>=1. Permanent signed amortization remains unrefuted.
status: proved
tier: 0
depends_on: [L4846]
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:59:03Z
---

# A wrong-sign coherent lift comparison on original sources

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4847_signed_coherent_lift_comparison/_proof|_proof]]: Author proof of L4847 with its exact quantifiers and limitations.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or
formal verification. The finite evidence supports only the stated clauses.

[[theory/g2_divergence/L4846_coherent_lift_relation_counts/_index|L4846 defines the coherent comparison and the source-specific relation counts used here]].
The weak-scale bounds use exact rational remainders. The useful-scale
bound has explicit rational phase enclosures, a complex-strip quadrature
estimate, and a conservative binary64 error allowance. The source9
witness has an empty A_0 packet; it does not refute the strict packet
sign. The source27 weak-scale witness has every packet present.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/_index|The source-correction construction explains the remaining permanent signed payment]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/_index|The finite evidence replays the exact witnesses and declared error bounds]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The original-source
permanent signed estimate and L528 remain open.
