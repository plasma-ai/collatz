---
name: theory/g2_divergence/L4738_equal_price_entry_bound/_proof
title: Factoring the equal-price competitor and bounding its forcing
desc: Removing the same number of final odd steps leaves a finite entry budget and bounds the source difference independently of the number of GE blocks.
tags: []
sources: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:15:00Z
---

# Factoring the equal-price competitor and bounding its forcing

***

**Verification.** Author-recorded argument and exact arithmetic checks;
no independent review.

Let the original entry word W have k odd steps, total halving count A
and deposit C_W, so x=(3^k n+C_W)/2^A. Equal complete prices force
both histories to have k+5J odd steps and A+7J halvings. Remove the
last 5J odd steps of the competitor. By
[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|L4730's nonnegative-scale GE factorization]],
their earlier odd source is

    y=2^s x+d, s>=0, d>=0,

and this suffix uses 7J+s halvings. For J=0 the same assertion
holds directly with y=x,s=d=0. The competitor's earlier word V
has k odd steps and A-s halvings. For k=0 the earlier source is
m=y>=x=n, contradicting m<n. Hence k>=1, and

    3^k m+C_V=2^(A-s)y,
    n-m=(C_V-C_W-2^(A-s)d)/3^k.                  (1)

All accelerated odd exponents are at least one. Thus the partial
halving sums A_i of W satisfy A_i>=i, giving

    C_W/3^k >= sum_(i=0..k-1)2^i/3^(i+1)
              =1-(2/3)^k.

For V every nonempty prefix price exceeds one, so its partial sums
B_i satisfy 2^B_i<3^i for i>=1. Since 3^i is not a power of two,
B_i<=floor(log_2(3^i)); also B_0=0. Consequently C_V/3^k<=U_k.
Equation (1), d>=0 and these two bounds yield

    n-m <= F_k := U_k-1+(2/3)^k.

The first accelerated exponent of each source is one: an exponent
at least two would give price at most 3/4. Thus n=m=3 modulo 4,
and n-m>=4. This proves the stated inequality.

The sequence F_k is nondecreasing, since

    F_(k+1)-F_k = [2^floor(log_2(3^k))-2^k]/3^(k+1) >=0.

Exact rational evaluation gives F_20<4 and F_21>4 (approximately
3.959286802 and 4.164483991 respectively). Therefore k<=20 is
impossible. The first value not excluded by the bound is not an
existence theorem. The common-price family of
[[theory/g2_divergence/L4737_positive_prefix_tie_family/_index|L4737 supplies a literal positive-prefix pair]]
at 23 odd steps; it does not establish sharpness of this entry bound.

The integer difference, the multiple-of-four condition and L4730's
literal ternary suffix factorization are essential. The argument
does not apply to a rational or binary-adic pair, or to sources with
different complete prices. Under 3x-1 the forcing signs reverse;
under 5x+1 the forcing coefficients and native prices change. No
control-map exclusion is obtained.

For the minimum application, an ordinary equal-price merger has the
same positive potential and remains in the merger-closed class. Both
sources are therefore potential minimizers. The
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|minimum's forward-price property]]
gives the prefix hypotheses used above. Choosing the least integer
among minimizers makes a smaller such source a contradiction; the
bound describes a necessary shape of that attempted construction.
