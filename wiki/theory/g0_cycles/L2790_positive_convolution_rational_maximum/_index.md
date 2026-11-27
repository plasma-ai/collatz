---
name: theory/g0_cycles/L2790_positive_convolution_rational_maximum
desc: "Positive cyclic convolution with arbitrary carry lifts need not decrease a positive rational cycle maximum."
tags: []
sources: []
id: L2790
statement: |
  Every positive cyclic convolution satisfying all the row, label,
  coefficient-denominator and target-positivity hypotheses of L2787
  sends a positive rational unit-forcing source cycle to a target whose
  maximum is no larger than the source maximum, without any further
  restriction on the carries or rank guard.
status: refuted
tier: 0
depends_on: [L2787]
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:45:18Z
---

# theory/g0_cycles/L2790_positive_convolution_rational_maximum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2790_positive_convolution_rational_maximum/_refutation|_refutation]]: An explicit positive dyadic convolution raises the rational maximum and fails both integer-spacing guards.

***

**Dependency role.**
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787 specifies the transport hypotheses tested here]].
The counterexample raises the unit-forcing rational maximum from 37/5
to 49/5. Multiplying by five gives an integer control with forcing five.
It is not a counterexample to ordinary unit-forcing L526.

**Standing.** Author-recorded refutation, tier 0, in
[_refutation.md](_refutation.md), with
[[research/g0_cycles/nonaffine_words/positive_convolution/evidence/_index|all exact rows retained in executable evidence]].

## Roadmap

The unqualified principle is false.
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788 repairs the ordinary rank step with explicit guards]];
uniform ordinary coverage remains open.
