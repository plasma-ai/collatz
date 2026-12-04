---
name: theory/g2_divergence/L4983_shallow_pd_small_cocycle/_proof
title: 'Proof of the small-cocycle shallow-pd family'
desc: |
  An explicit CRT tail gives global pd guards while the actual prefix cocycle has vanishing relative cost.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# Proof of the small-cocycle shallow-pd family

***

This proves [[theory/g2_divergence/L4983_shallow_pd_small_cocycle/_index|L4983]]. Write d(x)=v2(x+1).
A point x is pd when 3d(T^s(x))-2s<=3d(x) for every s>=0.

## Actual source identity

For one ordinary orbit z_h=T^h(n)+1, let O_h be its odd shortcut count
and A_h=2^h/3^O_h. An odd step has z_(h+1)=3z_h/2; an even step has
z_(h+1)=(z_h+1)/2. Hence

```text
A_h z_h=z_0+B_h,
B_h=sum_(s<h,T^s(n) even) A_s.                      (H1)
```

At an even step the ratio (z_0+B_(h+1))/(z_0+B_h) is 1+1/z_h; at an
odd step it is one. This is an identity along the same source, not a
worst-history bound.

## Ordinary globally pd construction

The defining congruence gives t=2 mod4, so t>=2. For i<r,
z_i=4 mod8 and f_2(z_i)=z_(i+1). Thus these are actual 110 blocks
and all the preterminal depths are two. Their values strictly increase.
The terminal p=z_r has depth one. Put k=(3p-2)/2^m; it is positive odd,
and

```text
k+1 <= 2*3^(2r+1),
(k+1)^3 <= 2^(2m+3).                               (H2)
```

Indeed t<2^(m+1) gives the first inequality by integrality, and the
second follows from 8*3^(6r+3)<2^(12r+9). One odd step and m-1
halvings take x=p-1 to k. At intermediate times 1,...,m-1 the depth is
zero. Thereafter the universal estimate z_j<=(3/2)^j(k+1) gives

```text
2^(3d_(m+j)-2(m+j))
 <= (k+1)^3*2^(-2m)*(27/32)^j <= 2^3.
```

Thus p-1 is globally pd at depth one. All preceding blocks have depths
at most two. From an earlier anchor the later pd bound is only weaker
because the elapsed time has increased; all z_i-1 are globally pd at
depth two or less. No assumption of eventual convergence is used.

## Vanishing relative cost

At time 3r, (H1) and the explicit endpoint give

```text
A_(3r)=(8/9)^r,
A_(3r)p=z_0+4(1-(8/9)^r).
```

Consequently B_(3r)=4(1-(8/9)^r) and the natural logarithm of the ratio
in the statement is strictly between zero and 4/z_0. More locally,
the even step of the i-th block has coordinate 9z_i/4, and

```text
sum_(even s<3r) 1/z_s
 <= (4/(9z_0)) sum_(i=0)^(r-1)(8/9)^i < 4/z_0.
```

Since z_0>=2*8^r-4, this cost tends to zero while the number of distinct
pd anchors is r+1. This contradicts a positive charge depending only on
the shallow depth bound, taken from this actual prefix cocycle.

The original source varies with r and grows at least exponentially.
The theorem therefore does not contradict a bound depending on a fixed
original source. It does not place these anchors outside a specified
common core and does not estimate the later cooling tail's cocycle.
Charging only actual boundary events or future certification cost needs
additional mathematics.

## Root conditioning and controls

Keeping the literal source and time removes a common-core deletion, but
leaves a single deterministic endpoint. A conditional table with one
occupied cell has determinant zero and equals its own rank-one marginal.
Thus zero conditional covariance does not remove any selected count.
After endpoint deduplication the surviving uniform obligation is precisely
L4954's fixed-source count, equivalent to L528.

The construction's global pd tail uses 27/32<1; the quinary replacement
125/32 fails. Positive signed and quinary cycles remain allowed by a
distinct-value consumer. In particular the ordinary 1,2 cycle has one
distinct shallow-pd value although its time multiplicity grows without
bound. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/diagnostics|rooted diagnostics]] give an exact
active-history boundary example and retain this distinction.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/evidence/_index|finite checks]] construct r=1,2,3,8,21,55,
replay every block and cooling step, and separately run the complete finite
pd test at every stated checkpoint. They check the formulas with exact
integers and rationals; the proof supplies the arbitrary-r conclusion.
