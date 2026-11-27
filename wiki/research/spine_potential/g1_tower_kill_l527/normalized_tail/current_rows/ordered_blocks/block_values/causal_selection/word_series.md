---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/word_series
desc: "Exact gap-one inversion and P9 functional equations, without identifying real and dyadic sums or assuming an arithmetic theorem."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/word_series

***

## Exact inversion

For a block of d_j ones and one zero in the chart
R->aR/2, R->(R+eta)/2, put D_j=sum_(i<=j)d_i and q=2/a.
Reversing K blocks gives

    R_0=2^K*q^D_(K-1)*R_K-eta*sum_(j<K)2^j*q^D_j.

For a compatible dyadic word the first term tends to zero dyadically,
so its chart bank is beta=-eta*sum_j 2^j*q^D_j. For a=3,d_j>=2
the real series also converges: each successive term ratio is at most
2*(2/3)^2=8/9. These are evaluations in two completions and do not
identify their values or force either to equal the original real bank.

## P9 grouped equation

For d_j=2+floor(j/8), j starting at zero, write

    A(z)=sum_(r=0)^7 (2q^2*z)^r,
    T_k=256^k*q^(4k^2+13k+2)*A(q^k),
    F(x)=sum_(k>=0) T_k*x^k, sigma F(x)=F(qx).

Summing D_j over the eight-term stages gives these exact exponents.
The coefficient ratio proves

    [A(q^(-1)*sigma)-256q^17*x*sigma^8*A(q*sigma)]F
        = A(q^(-1))*T_0.

Indeed the coefficient at x^k for k>=1 is

    A(q^(k-1))*T_k
      -256q^17*q^(8(k-1))*A(q^k)*T_(k-1)=0.

This is an order-15 scalar equation, with no claim of minimal order.
An equivalent eight-component expression is

    H_r(x)=sum_(k>=0)256^k*q^(4k^2+(13+r)k)*x^k,
    H_r(x)=1+256q^(17+r)*x*H_r(q^8*x), 0<=r<=7,
    F(x)=q^2*sum_(r=0)^7(2q^2)^r*H_r(x).

The natural single-component equation
F(x)=T_0+256q^17*x*F(q^8*x) is false. At q=2/3 its coefficient of x
differs by

    -4317307380485324800/12157665459056928801.

This does not exclude every scalar first-order equation. The formulas
are formal coefficient identities for nonzero q and transport to q=2/5;
the real convergence assertion uses q=2/3 and d_j>=2.

## Exact remaining input

No transcendence or simultaneous approximation theorem is a premise.
A schedule-specific arithmetic estimate would have to retain the original
bank, exact source allocation, all denominators, roots and primitive
content before it could be used for the paid supplier. Even success on
P9 would be a fixed-word calibration, not an arbitrary-H1 conclusion.

A finite collection of generic Pade values cannot exclude structured
or multipoint methods. A finite entropy calculation likewise supplies
no limiting density or dimension theorem. Those inferences remain
unproved; no no-go result is inferred from them.
