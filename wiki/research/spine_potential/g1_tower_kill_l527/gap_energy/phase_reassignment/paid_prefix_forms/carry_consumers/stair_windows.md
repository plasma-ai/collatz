---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/stair_windows
desc: Two-channel stair cancellation admits a low-degree exception, while exact function-field and product-mixture tests do not supply a cofinal height margin.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/stair_windows

For depths d_i=h+floor(i/2) and unit gaps, put t=2/3,
z=2^(h+1)/3^h and c_s=t^floor(s^2/4). The formal series satisfies
F(X)=1+X+tX^2 F(tX). Let Q_j=Psi_j*t^(-floor(j^2/4)), and write
Psi(Y)=A(Y^2)+Y*B(Y^2). At s>=deg Psi the exact convolution is

    [X^s](QF)=c_s*(A(t^(-s))+t^(-floor(s/2))*B(t^(-s))).

This is a coupled two-channel condition. A sufficient construction places
one factor 1-t^(s/2)Y at each even window position and one factor
1-t^s Y^2 at each odd position. The displayed middle-product height
estimate has ratio

    f_rho(x)=((x+1)^2-rho)/(x^2+rho), rho=3/2,
    max f_rho=(1+sqrt(10))/3<3/2<log2(3).

That estimate cannot prove the desired margin. It is not a lower bound on
all specialized primitive heights or all rational signed combinations.

## A necessary correction to root counting

It is false that each odd position must independently consume two roots,
or that every window of length n has minimum Q-degree n. For m=n=2,

    Q(X)=1-tX,
    c_2-t*c_1=0, c_3-t*c_2=0.

This degree-one polynomial cancels both requested coefficients. In the
Psi chart it is also a single linear product. The example does not supply
an asymptotic gain, but it prevents using the sufficient middle construction
as an exhaustion theorem. A general nonlinear-series barrier is likewise
not assumed.

## Exact finite function-field and mixture tests

Fraction-free elimination over Q[t] solves every m=n window for
1<=n<=24, removes the full polynomial gcd, and checks each cancellation
equation. The primitive Q_0 degrees for even n=2,4,...,24 are

    0,2,8,20,40,70,112,168,240,330,440,572.

For odd n=1,3,...,23 they are

    0,0,2,11,26,49,85,133,195,276,375,494.

The even list agrees with n(n^2-4)/24 on this finite domain. No all-degree
formula is proved. An even shift m to m+2r multiplies Q_j by t^(rj),
directly from c_(s+2)=t^(s+1)c_s; this accounts for the relevant even
window offsets without a new denominator theorem.

The product/dense mixtures retain all even roots, selected odd double
roots, and solve the remaining odd equations exactly. First, last and
spread selections are checked. All residual coefficients, endpoint terms,
evaluated denominators and full common factors are priced. Displayed gains
below are rounded logarithmic summaries, not the arithmetic used in checks.

| N,n | Extra odd double roots | Best tested gain |
| --- | ---: | ---: |
| 40,16 | 0 | -180.664 |
| 40,16 | 1 | -151.931 |
| 40,16 | 2 | -114.824 |
| 40,16 | 4 | -80.128 |
| 40,16 | 8 | 1.967 |
| 80,32 | 0 | -1989.162 |
| 80,32 | 1 | -1826.295 |
| 80,32 | 2 | -1658.138 |
| 80,32 | 4 | -1402.107 |
| 80,32 | 8 | -1035.124 |
| 80,32 | 16 | -146.040 |

The low-degree exception and the generic positive-cone lift show why neither
these finite values nor a function-field cubic fit can be called an intrinsic
barrier to rational signed source forms. The
[[theory/g1_tower/L3867_positive_carry_cone/_index|complete carry cone]]
removes the restriction to these generators, but exposes a different, still
open arithmetic input for nested sources.

The deep fixture repeats its depths six times, not twice. Applying this
two-channel middle polynomial on its windows at N=5,6,19 fails the requested
cancellation equations. The general prefix comparator remains valid there;
the special stair residual valuation cannot be imported without recomputing
the complete residual.
