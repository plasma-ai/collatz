---
name: theory/spine_potential/paid_excursion/L11400_nine_eighths_interval_consequence/_proof
title: "L11400: Proof"
desc: "Excluding positive binary 9/8 carry orbits forces fractional-part span at least 2/17 and excludes every eventual translated interval of width 1/8."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11400: Proof

***

Write xi(9/8)^n=g_n+f_n with g_n integral and 0<=f_n<1. If eventually
f_n lies in [s,s+l], then

    c_n=8g_(n+1)-9g_n=9f_n-8f_(n+1) in [s-8l,s+9l].

For l<2/17 this interval has length less than two, so its integer carries
lie in {c,c+1} for one fixed integer c. Put v_n=g_n+c. Since
8v_(n+1)-9v_n=c_n-c, these integers follow a binary carry recurrence.
They are positive after one fixed shift because xi>0 and (9/8)^n grows.
This contradicts the hypothesis. If limsup f_n-liminf f_n were below
2/17, a slightly larger eventual interval would still have length below
2/17, proving the stated span bound.

If instead f_n lies eventually in [s,s+1/8), then
c_n is in the open interval (s-1,s+9/8). For 0<=s<=7/8 its only integer
members are 0 and 1, including the endpoint cases of s. Thus g_n itself,
after one fixed positive shift, is the forbidden recurrence.

More generally, for coprime p>q the carry interval is
[(p-q)s-q l,(p-q)s+p l]. A consecutive pair c,c+1 transforms to the
specific native offset r only if c=r modulo p-q, by translating the
integer floor by (c-r)/(p-q). This phase is automatic at 9/8, but may
not be dropped for the other native rows.
