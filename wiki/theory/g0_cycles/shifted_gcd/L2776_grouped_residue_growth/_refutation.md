---
name: theory/g0_cycles/shifted_gcd/L2776_grouped_residue_growth/_refutation
title: "Refutation of grouped residue growth"
desc: "An exact length-eight minimum and a length-eleven witness defeat the proposed factor."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# Refutation of grouped residue growth

***

## Counterexample and complete base

Use the numerator recurrence

    N_0=0, B_0=T_0=0,
    N_(j+1)=3^t_j*N_j+2^(B_j+t_j+5),
    T_(j+1)=T_j+t_j, B_(j+1)=B_j+t_j+8.

Its unique full integral-input class is
r(W)=-N_m*3^(-T_m) modulo 2^B_m. The valuation of N_m is t_0+5<B_m,
so this representative is nonzero. The exact base minimum is

    a_8=51987683043911182323994029127157020204728320,

attained by (13,11,12,12,12,11,11,11). The word

    W=(13,11,11,11,13,12,11,12,12,18,14)

has T=138, B=226, positive D, and

    r(W)=11600051909060557521121021293135514514173724829899742773248.

Its exact comparison is

    r(W)/(2^48*a_8)
      =44250686298601369938358388111631448799796008414839717/
       55821349617103065002561907800102706809029839741255680 <1.

Thus a_11<=r(W)<2^48*a_8, refuting the universal statement at m=8.
No value of the unknown minimum a_11 is asserted.

The exact inputs are in `evidence/assets/grouped_residue_counterexample.json`
under the research owner. The checker in `util/grouped_residue_checks.py`
composes the numerator separately and verifies all eleven positive
ordinary return rows and their full cylinders. This ordinary prefix does
not close. Its positive rational fixed coordinate is

    201394366313081197581880013668312843253145731741034095634665022685184 /
    107143588059471673580972924326484974879858944973849993782763374546775.

## Why the finite minimum is certified

For fixed m, positivity gives (3/2)^T<2^(8m), hence a finite upper bound
on T. The checker obtains the largest possible T by exact integer
comparison and enumerates every t>=11 within the remaining total budget.
It computes every prefix residue by modular inversion of 3^T.

An extension's residue reduces to the prefix residue modulo the prefix
power of two, so least nonnegative representatives never decrease. A
prefix at or above the displayed a_8 cannot lead to a smaller residue.
The complete pruned traversal visits 476849 prefixes and rejects any
length-eight word with smaller residue. Direct evaluation of the attaining
word supplies the matching upper bound. The comparison is therefore an
exhaustive finite certificate, not reliance on a discovery minimum.

## Prefix-contraction repair and the surviving consumer

Every initial prefix of W has 3^T_j<2^B_j. Let b_m minimize over words
with this stronger property at every prefix. Then b_8>=a_8 while
b_11<=r(W), so b_11>=2^48*b_8 fails too. Adding prefix contraction does
not repair this supplier.

The weaker statement a_m->infinity is open here. It would imply the
ordinary exclusion: a positive ordinary fixed coordinate u for a word W
would realize W^k for every k, forcing a_(k|W|)<=r(W^k)<=u. This
consumer is a direct repetition argument and uses no logarithm theorem.
The counterexample defeats the proposed growth recurrence, not that
conditional consumer and not the global shifted-gcd bound.

The checks remain active under Python -O. Their scope is the exact finite
base and witness. No independent examination is claimed.
