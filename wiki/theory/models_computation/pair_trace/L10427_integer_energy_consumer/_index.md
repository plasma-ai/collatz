---
name: theory/models_computation/pair_trace/L10427_integer_energy_consumer
desc: "Distinct positive integer states give record and occupation consumers without a reciprocal-summability premise."
tags: []
sources: []
id: L10427
statement: |
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. For one positive integer
  m let o_n count the odd inputs before time n and put x_n=T^n(m),
  lambda_n=3^{o_n}/2^n, theta_n=x_n/lambda_n and
  h_n=lambda_n^{1/4}/theta_n. At every strict record n>=1,
  h_n>=exp(-5/9)m^{-5/4}x_n^{1/9}.
  Thus sup_n h_n<=C implies max_n x_n<=max(m,exp(5)C^9 m^{45/4}).
  A bounded orbit has h_n tending to zero; hence bounded h is equivalent
  to a bounded orbit. If the orbit is unbounded, then for every H>=1,
  sum_{n=1}^H h_n^2 >= (2/3)exp(-10/9)3^{-5/18}m^{-5/2}H^{11/9}.
  In particular h_n^2=o(n^{2/9}), or a zero lower limit of
  H^{-11/9}sum_{n=1}^H h_n^2, excludes an unbounded orbit.
  For 3 not dividing m, the constants exp(-5/9), exp(5), exp(-10/9)
  improve to exp(-5/12), exp(15/4), exp(-5/6), respectively.
status: proved
tier: 0
lean: Collatz.L10427.claim
depends_on: []
created: 2026-10-28T15:30:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/pair_trace/L10427_integer_energy_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_proof|_proof]]: Distinct positive integer states give record and occupation consumers without a reciprocal-summability premise.

***

This removes L6000 from the bounded-source and energy consumers. It does not supply a bound on h, and does not remove L6000 from an older liminf-only argument.

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review is asserted. The declaration
named in the `lean:` field, `Collatz.L10427.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states every part, the bounded-orbit equivalence, both
consumers and the improved constants for 3 not dividing m included. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
