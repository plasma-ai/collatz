---
name: theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price/_proof
desc: "Author proof of L9022 with complete native admission and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price/_proof

***

Equating the two affine endpoints gives the exact source formula

    m'=a m+((a-1)B+Qc)/P.

Thus integrality forces P | (a-1)B+Qc, and rearrangement gives the
stated difference. Because m and m' admit the same length-t parity
word, they are in the same residue class modulo Q=2^t. They are
distinct, so |m'-m|>=2^t.

Let lambda_j be the coefficient after j steps of U, with lambda_0=1.
Each odd step adds 1/(3 lambda_j) to the carry divided by coefficient;
an even step leaves that quotient unchanged. Therefore

    eta/lambda=sum_(j<t, odd input) 1/(3 lambda_j) <= t/3.

Liveness supplies lambda_j>=1, and also 1/lambda<=1. Taking absolute
values in the difference identity gives

    2^t <= |a-1|(m+t/3)+|c|.

For fixed m this is impossible at unbounded t for a fixed finite
set of a,c. The same conclusion holds if
max(|a-1|,|c|)=o(2^t/(m+t+1)). A gadget fixing the chosen endpoint
does not give a distinct m' and receives no such credit.

If 2^t>m, every positive source in this residue class other than m
is m+k2^t with integer k>=1. Among M distinct new sources the
largest is at least m+M2^t. Positive primitive edges strictly increase,
so a common descendant z is at least that large. For z=x_u on the
unchanged original orbit, T(x)+1<=(3/2)(x+1) implies

    M2^t < (3/2)^u(m+1).

In particular u>(t log 2-log(m+1))/log(3/2) for M>=1.
The assumption 2^t>m is essential: the retained large-source tests
at t<=512 are tests of admission before that threshold.

A stronger, uniform residue-preservation repair is also expensive.
For J(x)=2^d x+c to preserve every class modulo 3^k requires
3^k | 2^d-1 and 3^k | c (test x=0 and x=1). For d>0,

    v_3(2^d-1)=0                 if d is odd,
    v_3(2^d-1)=1+v_3(d/2)       if d is even.

The second identity follows by expanding 4^s-1 and inducting on
v_3(s); multiplication of s by three adds exactly one factor of
three. Thus d>=2*3^(k-1). Actual admission of one particular prefix
can hold without these stronger uniform conditions.

The exact translated control m'=m+2^t has J(x)=x+3^o and saturates
the source difference before the coarse carry bound. The evidence
replays this construction on the eleven optima, on the native
negative cycle, and on native five. For odd multiplier five the
corresponding carry bound is t/5 and height growth cap is 5/2.
For the negative cycle a zero difference would not be a distinct copy.
These valid copying restrictions do not imply termination of either
control. Relabeling the entire old word is outside this theorem.
