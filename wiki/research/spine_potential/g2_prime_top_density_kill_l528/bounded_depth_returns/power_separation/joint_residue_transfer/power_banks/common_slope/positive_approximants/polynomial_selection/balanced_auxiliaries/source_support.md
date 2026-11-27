---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/source_support
title: "Nonlinear and power-aligned auxiliary costs"
desc: "Homogenized source values and diagonal supports retain the original power, with every coefficient, monomial width and zero-value exception charged."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Nonlinear and power-aligned auxiliary costs

***

The general nonlinear certificate is
[[theory/g2_divergence/L4789_paid_auxiliary_values/_index|L4789]].
For P(X,Y)=sum P_j(X)Y^j, deg P_j<=d, formal order m and degree k,

    J=a^d sum_j P_j(b/a)(-A_0)^j M^(k-j),
    b^m divides J,       |J|<=a^d C(A_0+M)^k.

Nonzero J is essential; k+1 independent evaluated coefficient vectors
would ensure one. Increasing k pays the full growing source factor.
At fixed k it is constant along one infinite orbit, but a variable-k
construction must charge it.

## An exact-power support

[[theory/g2_divergence/L4790_power_aligned_support/_index|L4790]] makes the original
power visible before choosing monomials. Put Y=D+EF and
Y(b/a)=-c_0*3^nu in Q_2, with all quantities derived from the one
original source. A monomial X^iY^j has ternary exponent
L(i,j)=nu*j-o*i after evaluation. For a support S,

    J=sum_S c_ij(-c_0)^j b^i 3^(L(i,j)-L_min).

Formal order m implies b^m divides this ordinary integer. For J!=0,

    b^m <= sum_S |c_ij|c_0^j b^i 3^(L(i,j)-L_min)
         <= C b^I c_0^K 3^(L_max-L_min).

The support may follow nu*j=o*i to trade degree for band width.
Its integer kernel, coefficients and nonzero evaluation must still be
provided. In the intended asymptotic regime nu is fixed, I grows with m
and K may grow like o*m/nu. Tests with nu far larger than m and K=1
do not establish that regime.

At an accumulated actual bank (T,O,B), keep

    22*2^T z=7*3^(N+O)+22B-7*3^O,
    D=a[Q(22B-7*3^O)+22E_v*2^T], E=22*2^T M,
    c_0=7Q, nu=N+O+o.

The simplest truncation auxiliary Y-Y_m, multiplied by a^(m-1),
is exactly -22*2^T*b^m*w_m. Thus it recovers the affine return
identity. This is a precise failed construction, not a prohibition on
other supports.

For both nonpower controls U=3^s U_0 the full core remains in
c_0=7Q U_0. For the seven repeated-past fixtures, the generic
choice Y=MF and A_0=c_0*3^nu retains their entire source core in
c_0, including the original 2^(nt) price. It supplies no special
periodic-past height improvement.

## Exact countermodel to an overly broad supplier

Fix any nu>=1. The ordinary recurrence

    w_0=3^(nu-1), epsilon_j=w_j modulo 2,
    w_(j+1)=(3w_j+epsilon_j)/2

is positive and increasing forever. Its binary series satisfies
F(2/3)=-3^nu in Q_2. Thus it has one fixed ordinary root and one
fixed exact power. It refutes any below-price nonzero supplier whose
hypotheses include this complete-digit system. It is not a sparse
23/32 realization and does not refute the actual sparse supplier.

For nu=5,11,23, supports with I=ceil(3m/5) and a band of width
about 5nu/2 have saturated kernels computed by unimodular HNF and
then reduced by LLL. LLL is only a witness finder.

| nu | m | kernel dimension | returned zero-value rows | returned rows below price |
| --- | ---: | ---: | ---: | ---: |
| 5 | 40 | 32 | 1 | 0 |
| 5 | 80 | 64 | 63 | 63 |
| 5 | 120 | 96 | 95 | 95 |
| 11 | 120 | 68 | 67 | 67 |
| 23 | 120 | 62 | 0 | 0 |

At nu=5, the first returned nonzero row has l1 norm 248524 at m=80
and 49576958159 at m=120. Every row below price necessarily
vanishes, by the integer bound itself. These are selected witness
heights, not shortest-vector minima.

For the six unchanged Thue-Morse/LCG sources in the three actual
alphabets, m=32,64 yields K=1 and evaluation rank two. A Cauchy
root bound, using the full original nu, certifies nonvanishing for
each nonzero evaluated polynomial without constructing 3^N. The
maximum l1 bit lengths lie in 20--24, 27--31 and 25--29 for the
three alphabets. The unchanged source price exceeds all finite gains.
The complete 128-macro source word and its terminal guard are replayed
before any cut is used.

The separate quadratic construction gives evaluation rank three on
the same twelve cuts. On the complete-digit control with A_0=3,
the quadratic cuts m=40,80,120, d=16,32,48 return respectively
11,19,27 rows, of which 10,18,26 have zero value. Their first
nonzero norms are 15062, 857266611 and 23866371512112.
Adding F^2 does not remove the source-zero exception.

The live input is a fully paid escaping coefficient bound using
the actual sparse source and literal guards. Neither algebraic rank
nor a power written in the source supplies it.
