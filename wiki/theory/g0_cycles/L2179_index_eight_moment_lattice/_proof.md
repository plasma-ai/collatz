---
name: theory/g0_cycles/L2179_index_eight_moment_lattice/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2179_index_eight_moment_lattice/_proof

***

Put p_i=2^(e_i). The actual odd rows give
m y_i+c=p_i modulo 4. Since p_i is even and m is odd, multiplication
of p_i by m^(-1) does not change it modulo 4. Thus

    y_i-p_i=-m^(-1)c modulo 4.

All source differences lie in the lattice with basis (2,2),(4,0),
of index eight. In particular eight divides the index of L once
full rank is shown.

Choose i,j such that e_i=e_j=1, e_(i+1)=1 and e_(j+1)=2.
The congruence just proved makes the next values differ by two
modulo four. Subtracting the two source rows gives
m(y_i-y_j)=2(y_(i+1)-y_(j+1)), so v_2(y_i-y_j)=2.
This is a horizontal moment difference. Pair it with a difference
to a point labeled 2, whose power coordinate is four. The determinant
is nonzero and has exact two-adic valuation three. Thus L has rank
two and the two-part of its index is exactly eight.

If an odd prime q divided the index, the differences would lie
in a line over F_q, giving an affine relation
A y_i+B p_i+C=0 modulo q. Because p_i includes both two and four,
A cannot be zero. Write y_i=alpha p_i+beta. If alpha=0, all y_i
equal beta; the source rows with powers two and four force beta=0,
contradicting gcd_i y_i=1. Thus alpha is nonzero. The sources i,j
above have equal power two, hence equal values modulo q. Their
row equations force equal next values modulo q. Their next powers
are two and four, so the affine relation makes these values differ
by 2 alpha, a contradiction. No odd prime divides the index.

The index is therefore exactly eight. Inclusion and equal finite
index give equality with the stated coset. Every actual odd row
(z,2^f) satisfies its congruence. Writing its difference from one
source point as an integer combination of source differences gives
signed integer coefficients of sum one and both requested moments.

## Scope and controls

For a literal unit-offset integer cycle, gcd_i y_i=1 follows from
the rows: any common divisor would divide one. The two local
exponent patterns remain separate hypotheses; they are not proved
for every hypothetical cycle. Negative forcing and multiplier five
satisfy the same theorem. The small exact calibration checks 789
qualifying numerator clearings for multiplier three and 60 for five,
with either sign, and finds the asserted index in every case.

In this family a signed bounded-mean construction has no additional
affine-lattice filter on actual odd rows. Recurrence on the chosen
integer interval remains a global question. No zero-space rank or
lattice saturation is mistaken for cycle exclusion.
