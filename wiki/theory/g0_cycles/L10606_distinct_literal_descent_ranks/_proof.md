---
name: theory/g0_cycles/L10606_distinct_literal_descent_ranks/_proof
desc: "An exact positive literal decomposition can lower excess and exit count while increasing primitive period-maximum rank, already on an ordinary 3x+5 source."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10606_distinct_literal_descent_ranks/_proof

***

The source rows are 2*37=3*23+5, 4*29=3*37+5 and
4*23=3*29+5. Here C=(23,74,232) and E=2^(5-3)-1=3.
The formula H=sum_(j=0)^2 2^(-j-1)Y^j W gives (2,7,20).
Direct multiplication yields the stated Z and Q, the paid-cofactor
identity (Y-3)Q=5Z, and the strict escape 30>24.

The prefix vectors are

    T(113)=(1,2,4), T(131)=(1,2,16), T(311)=(1,8,16).

Their respective literal phase vectors are (19,31,49), (31,49,19)
and (49,19,31). All rows and seams hold with forcing five. Weighted
by 2,1,3 the prefix vectors sum to (6,30,72); their coordinatewise
products with the phase vectors sum to (216,678,2184).
All three words have one exponent above one, whereas 122 has two.
Every word has primitive length three and sum five. The maxima therefore
give the two rank comparisons exactly as stated.

There are only binomial(4,2)=6 positive words at these counts: the three
rotations of 122 and the three rotations of 113. Their phases are the
two displayed ordinary cycles, with maxima 37 and 49. In particular
no target at these counts has maximum below 37. The example distinguishes
two valid consumers; it does not refute a consumer whose conclusion is
only the excess-exit rank drop.
