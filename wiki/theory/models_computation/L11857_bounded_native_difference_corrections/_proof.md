---
name: theory/models_computation/L11857_bounded_native_difference_corrections/_proof
desc: "Backward summation forces incompatible integer corrections on two consecutive alternating phases; every finite obstruction has a positive native source."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# theory/models_computation/L11857_bounded_native_difference_corrections/_proof

***

This is the author-recorded proof of
[[theory/models_computation/L11857_bounded_native_difference_corrections/_index|the bounded-correction obstruction]].
There are no external mathematical premises or independent verification.

Put x_n=(-1)^(n+1)/17. Then 8x_(n+1)-9x_n=(-1)^n. If the
corrections in the statement exist, h_n=x_n+b_n satisfies

    8h_(n+1)=9h_n+e_n,       e_n in {0,1}.

Backward summation gives, for 0<=t<N,

    h_t=(8/9)^(N-t)h_N
        -(1/9) sum_(j=0)^(N-t-1) e_(t+j)(8/9)^j.

The nonnegative sum after the minus sign is at most
1-(8/9)^(N-t), and |h_N|<=B+1/17. Suppose the claimed inequality
fails. Necessarily N>=2, and

    (8/9)^(N-1)(B+1)<1/17.

For t=0,1 the upper bound is therefore h_t<1/17. The lower bound is
at least -1-(8/9)^(N-t)(B+1/17), hence is greater than -18/17.
Consequently both h_0,h_1 belong to (-18/17,1/17). Since
h_0=-1/17+b_0 and h_1=1/17+b_1 with integer b_0,b_1, this forces
b_0=0 and b_1=-1. But then e_0=1+8b_1-9b_0=-7, a contradiction.
This proves the inequality, including B=0 and N=1.

## Actual positive native witnesses

For a binary word w=epsilon_0...epsilon_(t-1), define

    P_w=sum_(i=0)^(t-1) epsilon_i 8^i 9^(t-1-i),
    c_w=-P_w*9^(-t) modulo 8^t,       0<=c_w<8^t.

Its least positive source is c_w if c_w>0 and 8^t otherwise. Every
prefix guard follows from the final congruence, reduced modulo the
appropriate power of eight. Replaying this one positive integer gives
positive integers throughout, because each map is (9g+epsilon)/8.
Take w=0101... of length N+1. Its actual first differences satisfy

    K_n=(g_n+epsilon_n)/8,
    8K_(n+1)-9K_n=epsilon_(n+1)-epsilon_n=(-1)^n.

For any fixed B, choosing N with 9^(N-1)>17(B+1)8^(N-1) therefore
gives a positive native window with no bounded correction of this form.
The source stays fixed throughout that window. Arbitrarily long finite
windows need not come from one infinite positive source.

A related local repair also fails. Suppose a correction is determined
only by a fixed finite digit context at each interior position. On a
long enough alternating input, its context at positions n and n+2 is
identical, so b_(n+2)=b_n. Choose n with D_n=1 and D_(n+1)=-1.
Eliminating b_(n+1) from the two corrected steps gives

    17b_n=1-9e_n-8e_(n+1) in {1,-8,-7,-16}.

None of these integers is divisible by 17. This excludes that context-only
rule without needing a specified bound. A rule that also reads the original
source or a growing boundary is outside the assertion.

## Scope and controls

Positive integrality enters at the cylinder realization and at b_n being
integers. The rational x_n above is only a comparison solution. For the
3x-1 native fixed sources 0 and 1, the actual first differences vanish;
they do not supply the alternating positive-growth premise. The familiar
3x-1 and 5x+1 cycles are not the asserted growing native paths, so this
obstruction neither removes those cycles nor proves boundedness of either
control map.
