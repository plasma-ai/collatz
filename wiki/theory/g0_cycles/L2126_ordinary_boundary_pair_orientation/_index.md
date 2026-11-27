---
name: theory/g0_cycles/L2126_ordinary_boundary_pair_orientation
desc: "Open orientation inequality for two ordinary unit paths with twisted height and closed normalized sum."
tags: []
sources: []
id: L2126
statement: |
  Let t,a be positive integers with 3^t<2^a<4^t. Let x_0,...,x_t
  and y_0,...,y_t be positive odd integer paths satisfying
  2^e_i*x_(i+1)=3*x_i+1 and 2^f_i*y_(i+1)=3*y_i+1, with positive
  integers e_i,f_i. Suppose h_0 is an integer,
  h_(i+1)=h_i+f_i-e_i, sum e_i=a+h_0 and sum f_i=a-h_0.
  Thus h_t=-h_0. Put H_i=abs(h_i), assume H is nonconstant, and set
  R_i=2^max(-h_i,0)*x_i, T_i=2^max(h_i,0)*y_i,
  S_i=R_i+T_i, U_i=R_i-T_i. If S_t=S_0, then U_0*U_t>=0.
status: open
depends_on: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-27T00:50:57Z
---

# theory/g0_cycles/L2126_ordinary_boundary_pair_orientation

[[theory/g0_cycles/_index|..]]

***

This inequality remains **open**. It keeps ordinary integer paths and
the boundary valuations {0,H_i} at every phase. It does not assume
that the two paths form a closed cycle, that they have no common
values, or that their first values are global minima. There is no
claim of strict weakness or established keystone status.

## Consequence if proved

An actual primitive ordinary source of length 2t supplies x_t=y_0
and y_t=x_0, hence U_t=-U_0. Moreover U_0 is nonzero: when h_0 is
nonzero the two normalized valuations differ; when h_0=0 equality
would violate primitivity. L2126 would therefore exclude the
nonconstant-height primitive even-even unit sources directly. This
is a stronger proposed route than merely constructing a target in
the strip. It would not cover odd-gcd or coprime primitive sources.

## Exact gap and first test

Writing alpha_i=e_i+min(h_(i+1),0)-min(h_i,0) and
$c_j=3^{t-1-j}2^{\sum_{i<j}\alpha_i}$ gives

$$2^aU_t=3^tU_0-\sum_j c_j\operatorname{sign}(h_j)(2^{H_j}-1).$$

The required sign of the right side relative to U_0 is unproved.
Local order at alpha>=H is available, but
[[theory/g0_cycles/L2124_ordinary_sum_return_order/_index|the relaxed complete-return order statements are false]].
The [boundary analysis](../../../research/g0_cycles/coupled_height_excursions/height_strip/boundary_orientation.md)
retains a nonvacuous ordinary example and the exact missing closing
congruence. Its finite test found no orientation reversal in its
stated domain; it is not evidence of the universal inequality.

[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127]]
gives an exact ordinary residue window and rewrites the inequality
as $|\delta|\ge|\eta|$, with $\delta=y_0-x_t$ and
$\eta=y_t/2^{h_0}-y_0$ after making h_0 nonnegative.
The finite continuation ranks hold only for nonzero delta.
An actual source has delta=0, so their termination does not settle
this open assertion. Ordinary boundary pairs can also have entirely
disjoint paths above one; an overlap-only reduction is false.

## Roadmap

Attack order reversal using complementarity and ordinary inverse
congruences at every phase, particularly where alpha<H permits a
local crossing. The finite matching test and exact examples are in
the [evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md).
