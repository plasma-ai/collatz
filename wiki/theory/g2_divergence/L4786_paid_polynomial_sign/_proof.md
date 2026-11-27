---
name: theory/g2_divergence/L4786_paid_polynomial_sign/_proof
title: Sign from a determinant with coefficient costs
desc: Formal order gives an arithmetic determinant lower bound; a real triangle bounds two negative ratios, and a positive ordinary integer pays the source.
tags: []
sources: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T11:53:37Z
---

# Sign from a determinant with coefficient costs

***

This proves
[[theory/g2_divergence/L4786_paid_polynomial_sign/_index|L4786]]
at author standing. Polynomial norms are sums of absolute integer
coefficients. The zero polynomial has degree minus infinity.

Put R_i=B_i F-A_i. Its coefficients below m vanish. Since d<m,
its coefficients at degrees at least m come from B_i F alone,
and each has absolute value at most L_i. Therefore

    |R_i(x)| <= L_i x^m/(1-x).                         (1)

Assume that neither evaluated ratio is finite and nonnegative.
The nonzero determinant excludes a zero evaluated pair. If B_i(x)
is nonzero, the ratio is negative. Orient each evaluated pair
simultaneously so A_i(x)<=0 and B_i(x)>=0; this also covers B_i(x)=0.
Writing u_i=|A_i(x)| and v_i=|B_i(x)| gives

    u_i+F(x)v_i=|R_i(x)|.

For two points in these scaled positive triangles,

    |u_1 v_2-u_2 v_1| <= |R_1(x) R_2(x)|/F(x).

Indeed both nonnegative products on the left are at most the
displayed right side; their difference has no larger absolute value.
Using (1),

    |A_1(x)B_2(x)-A_2(x)B_1(x)|
      <= L_1 L_2 x^(2m)/((1-x)^2 F(x)).               (2)

The integer polynomial D=A_1 B_2-A_2 B_1 is divisible by X^m
and has degree at most 2d. Because D(x) is nonzero, necessarily
2d>=m, and a^(2d)D(b/a) is a nonzero integer divisible by b^m.
Consequently

    |D(x)| >= b^m/a^(2d).

Combining this with (2) contradicts the assumed strict inequality.
This proves the sign conclusion. If F=0, the direct pair (0,1)
is available instead, but that case is outside the stated sign test.

For the source bound, select a finite nonnegative pair and orient it
so the ordinary integers

    p=a^d A(x)>=0,   q=a^d B(x)>0

have these signs. They need not be relatively prime. Formal order,
a odd and b=2^t give v_2(qF(x)-p)>=tm. Since v_2(M)=delta,
the assumed source congruence yields

    I=A_0 q+Mp>0,
    v_2(I)>=min(tm+v_2(q),tm+delta)
           =tm+min(v_2(q),delta).

Also |p|,|q|<=a^d C because 0<x<1, so

    2^(tm+min(v_2(q),delta)) <= I <= (A_0+M)a^d C.

Discarding the nonnegative extra valuation and taking logarithms
proves the claimed bound.

The sign and ordinary-integer hypotheses are essential to this
last step: I is nonzero and 2^v_2(I)<=I. A two-adic source alone
supplies neither this real inequality nor the paid source height.
The finite adverse pairs in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|evidence]]
show that dropping L_1 L_2 from the sign test is false. Native
3x-1 and literal 5x+1 controls are retained there; no universal
orbit exclusion is inferred from this arithmetic implication.
