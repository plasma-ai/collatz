---
name: theory/models_computation/L11176_native_useful_height
title: "Useful primitive height on cofinal native unit orders"
desc: "The explicit remaining height supplier is conditional on a hypothetical divergent source and is equivalent to no divergence by its consumer."
tags: []
sources: []
id: L11176
statement: |
  For every positive integer x_0 whose positive ternary shortcut orbit
  diverges, there exist epsilon>0 and C(x_0)<infinity such that at
  infinitely many orders n>=2 with det(y_(i+j+1))_(0<=i,j<n)
  a unit in Z_(2),
  there are polynomials A,P in Z[X], of combined coefficient content one
  and degree at most n-1, with A E_(2n-1)-P=0 mod X^(2n-2),
  x_0 A(2)+P(2) nonzero, and
  ||A||_1+||P||_1<=C(x_0) 2^(n-1) exp(-epsilon n).
  Here o_j=sum_(k<j)(x_k mod 2), y_j=x_j/3^o_j, and
  E_(2n-1)(X)=sum_(j<2n-1)(x_j mod 2) X^j/3^o_(j+1) is the
  complete normalized correction polynomial of that same original,
  with every denominator and endpoint retained.
status: open
depends_on: ["L11171", "L11172"]
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:16:00Z
---

# Useful primitive height on cofinal native unit orders

[[theory/models_computation/_index|..]]

***

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171 supplies the complete native identities and primitive divisibility]]; [[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172 supplies cofinal unit orders at the unchanged source]].

This is an explicit conditional supplier, not a result. It is equivalent
to absence of divergent positive ternary orbits by the consumer and vacuity:
its asserted norm bound would make a nonzero integral value smaller than
its divisor for large n; if no such orbit exists, the statement is vacuous.
Thus this formulation is not a strictly weaker keystone. It does not address
nontrivial cycles or universal acquisition of the other source consumers.

## Roadmap

The cofinal orders and nonzero degree-bounded contact pairs exist under the
hypothetical-source premise. Their required primitive coefficient bound is
unproved. The [[research/models_computation/native_source_modules/argument|argument]]
retains the priced quotient and inverse-scalar repairs, their first tests,
and the remaining seven consumer obligations. Standing is open.
