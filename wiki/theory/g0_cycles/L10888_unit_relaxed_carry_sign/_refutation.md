---
name: theory/g0_cycles/L10888_unit_relaxed_carry_sign/_refutation
desc: "Argument and exact qualifications for L10888."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10888_unit_relaxed_carry_sign/_refutation

***

The exact counterexample is the next paragraph. Its symbol beta is defined in section 4 of [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|the proof of L10887]]. Its actual-normalizer boundary is in section 7.4 of [[research/g0_cycles/dyadic_hole_lifting/actual_transport/three_cluster_ratios|three cluster ratios]].

The relaxed sign counterexample remains exact: on the literal K306 source,
(3,145,279)/(11,146,280) has actual divisors 1,1 and units 1/1944,1/48.
Replacing only the second unit by 1/5832 makes all three leading amplitudes
match, with delta=1, beta=-3753/16384 and R=3753/8192>0.

The checker uses the fixed witness in
wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/assets/cluster_inputs.json and reconstructs the actual units before
performing the single stated replacement.

Verification record: author argument and exact checks only. External premises
retain the qualifications at their consumption sites. No independent review
or promotion is claimed.
