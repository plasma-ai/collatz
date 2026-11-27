---
name: theory/g0_cycles/L2598_bounded_balanced_cut_coefficients
desc: 'L2598: a positive literal-unit closed word containing exponents one and two admits a balanced integer cut of value 2/q with coefficients bounded by six times the largest row multiplier.'
tags: []
sources: []
id: L2598
statement: >-
  Let positive rational y_0,...,y_(K-1) satisfy
  2^e_i*y_(i+1)=3*y_i+1 cyclically, where the positive integer
  exponents include both one and two. Let q be their common reduced
  denominator and H=2^(max e_i). There is an integer vector c with
  sum c_i=0, sum c_i*y_i=2/q, and max_i abs(c_i)<=6*H.
  Its support may include all K vertices. There is also an integer
  balanced vector with this value supported on at most four vertices,
  without the asserted coefficient bound. These cuts have core 1/q;
  at q=1 they have value two and do not give a strict certificate.
status: proved
tier: 0
depends_on:
  - L2596
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:39:33Z
---

# theory/g0_cycles/L2598_bounded_balanced_cut_coefficients

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2598_bounded_balanced_cut_coefficients/_proof|_proof]]: A four-vertex Bezout cut and exponent-class rounding in the balanced row kernel give a coefficient bound independent of length and denominator.

***

The [proof](_proof.md) first uses the literal-unit constant to remove
the zero alternative, then rounds within exponent classes while
preserving both balance and exact value. The bound is independent of
K and q, but depends on the largest exponent.

**Dependency roles.**
[[theory/g0_cycles/L2596_balanced_cut_value_module/_index|L2596 supplies
the primitive common-denominator reduction and numerator gcd]].
The sparse construction and the rounding argument are proved here.

**Verification record.** Complete author-recorded proof, tier 0.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/_index|exact
checker]] reconstructs seven sources, checks the selected integer
vectors and every value and rounding bound, and tests the offset
clearings. No independent review or formalization is claimed.

## Roadmap

Coefficient blowup is removed for words containing exponents one and
two. Value-preserving reduction cannot turn the equality at q=1 into
strictness. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|remaining
weighted-cut problem]] requires a source-conditioned size estimate,
and separately requires coverage of words without exponent two.
