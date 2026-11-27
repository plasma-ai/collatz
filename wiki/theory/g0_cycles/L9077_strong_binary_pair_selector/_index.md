---
name: theory/g0_cycles/L9077_strong_binary_pair_selector
desc: "Strong normalized ordinary quotient sizes do not force a two-sided pair-spacing certificate, even for binary words."
tags: []
sources: []
id: L9077
statement: |
  Let w be a primitive positive binary exponent word containing1, with
  D=2^A-3^K>0, G=gcd(N,D), delta=D/G, unit-forcing rational phases x_j
  and native odd integer phases X_j=delta*x_j. At valley i let r_i
  count the following ones and n_i^- the preceding twos; put
  H_i=(X_i+delta)/2^(r_i+1), T_i=(X_i-delta)/(2*3^(n_i^-)).
  Suppose these odd quotients satisfy every complete cyclic row
  2^r_i H_i-3^(n_i^-)T_i=delta and
  3^r_i H_i-4^(n_i^+)T_(i+1)=delta, where n_i^+ counts the following twos,
  as well as T_i>=5delta, H_i>=5delta for odd r_i and H_i>=delta for even r_i.
  Then there are distinct phases i,j with
  0<|x_i-x_j|<2^(A_alpha+1)3^beta, where alpha is their maximal common
  future, A_alpha its exponent sum, and beta their maximal common past.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# theory/g0_cycles/L9077_strong_binary_pair_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9077_strong_binary_pair_selector/_refutation|_refutation]]: Strong normalized ordinary quotient sizes do not force a two-sided pair-spacing certificate, even for binary words.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
gives the argument. No independent review or ordinary-source existence theorem
is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|The complete-source carry sketch]]
places this result against the binary and nonbinary ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|The exact evidence account]]
states the input domains, arithmetic, full command, and finite limitations.
The uniform conclusions depend on the displayed mathematical arguments.

## Roadmap

The stated refutation is complete at author standing.
Ordinary binary and nonbinary selection remain open in the linked sketch.
