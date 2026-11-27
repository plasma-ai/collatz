---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/second_evaluation
title: "What the second source evaluation supplies"
desc: |
  The literal unit-point congruence, its small exact-zero threshold, and the scope of positive rational cycle controls.
tags: []
sources: []
created: 2026-10-30T08:37:42Z
updated: 2026-10-30T08:48:11Z
---

# What the second source evaluation supplies

***

For a complete literal F with infinitely many even letters,

    1+F_<=j(1)=2^E_j,

so F(1)=-1 in Z_2. This is additional arithmetic information; it is not
an exact root of every native contact form at (1,-1).

Let m>=3, N=2m-2, h=ceil(m/2)-1 and A native. In every residual
coefficient of A(z,F) at index at leastN, a P1 term uses a coefficient
c_j at index at leastm; a P2 term uses [F^2]_j with j>=m. At least
one factor in the latter has index >=ceil(m/2). Since nonzero c_j has
valuation E_(j-1), all residual coefficients are divisible by2^E_h.
Their valuations tend to infinity, so evaluation at1 is justified and

    A(1,-1)=0 mod 2^E_h.

The coefficient triangle inequality and the cumulative identity give

    |A(1,-1)|<=rho^(-(m-1))||A||_w,
    2^E_h<=rho^(-h)(1+M_m).

Hence the automatic exact-zero price threshold is at most
(1+M_m)rho^(m-1-h), exponentially small under polynomial mass. The
congruence prices no free extra exact root. The
[[theory/g1_tower/L12581_two_point_nonliteral_source/_index|two-evaluation countercontrol]] shows that even both full source identities, finite mass and long gaps cannot replace the deposit-by-deposit literal law.

## Positive rational cycles and the hypotheses they violate

Take positive integers k,e and the periodic parity word (1^k 0^e)^infinity
with 2^(k+e)>3^k. Its
complete literal source is

    F=(2^e-1)z^k/(1-2^e z^k),
    C=-F(rho)=(2^e-1)2^k/(2^(e+k)-3^k)>1.

Indeed x0=C-1=(3^k-2^k)/(2^(k+e)-3^k). During the first k odd
steps, x_i+1=(3/2)^i C is even for i<k and odd for i=k. The resulting
x_k=2^e x0 then undergoes exactly e even steps and returns to x0.
Thus the indicated rational cycle has the stated parity word.

This is a positive rational source with odd denominator; the ordinary
integer claim is not extended to it silently. Put q=1-2^e z^k and
p=(2^e-1)z^k. At m>2k+1, the numerator q^2 A(z,p/q) has degree
at most m-1+2k<N and order at leastN. It is identically zero. Since
q(rho) is a 2-adic unit, every native form is captured at -C and the
positive cone is empty. This is a full-module statement.

For k7,e5, the allowance (1+M_m)^2(4/3)^D has asymptotic logarithmic
rate (2/7)(5-7log2(3/2)+log2(4/3)), about0.377 bits per order, below
log2(4/3). Thus literal data, positive rational C, sparse deposits and
putting the mass inside the allowance do not guarantee selection.

These cycles violate BOTH H1 and polynomial mass: their real mass grows
exponentially, with rate(e-klog2(3/2))/k per odd ordinal. They therefore
do not prove that H1 is individually necessary in a supplier already
assuming polynomial mass. H1 is also not equivalent to nonperiodicity;
a nonperiodic concatenation of110 and1110 has bounded odd depths and
finite real mass, but not H1. These distinctions keep the missing
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|whole selected-price input]] at its actual scope.
