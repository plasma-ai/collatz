---
name: theory/spine_potential/paid_excursion/L12963_negative_roots_without_energy_payment/_proof
title: "L12963: Persistent negative source roots do not bound critical energy"
desc: "Persistent negative source roots do not bound critical energy."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12963: Persistent negative source roots do not bound critical energy

***

## A positive moment kernel

Here h_n=int_0^1 x^n(1-x) dx and sum h_n=1. Define

    F_h(x)=1/[h!(1-x)] (d/dx)^h [x^h(1-x)^(h+1)]
          =sum_(j=0)^h (-1)^j binom(h,j)binom(h+j+1,j)x^j.

Integrating by parts h times gives
int_0^1 x^i(1-x)F_h(x)dx=0 for every i<h: the polynomial inside
the derivative vanishes to the required orders at both endpoints.
These are exactly the h carry-row equations for the coefficients of F_h.
The leading h-by-h moment matrix is positive definite, since its
quadratic form is int_0^1 p(x)^2(1-x)dx>0 for every nonzero polynomial
of degree below h. Its rank is h. Thus the h+1-column kernel is the
single displayed direction, which supplies the source-one minimum
after normalization.

## Source value, sign and full energy

At x=1 the derivative formula gives F_h(1)=(-1)^h(h+1).
Integrating F_h against 1 by parts h times, all endpoint terms vanish
even with the factor (1-x)^(-1), leaving

    int_0^1 F_h(x)dx=(-1)^h int_0^1 x^h dx=(-1)^h/(h+1).

The source pairing is therefore

    sum_j beta_j Gamma_j
      =(m+1)F_h(1)-int_0^1 F_h(x)dx
      =F_h(1)(m+1-1/(h+1)^2).

It is nonzero at m=27 and vanishes at r_h=-1+1/(h+1)^2<0. The leading
coefficient is (-1)^h binom(2h+1,h). Its contribution alone to the
normalized sum (j+1)^2 beta_j^2 yields

    E_(h,h)>=binom(2h+1,h)^2/(m+1-1/(h+1)^2)^2 -> infinity.

Allowing other finite widths does not give a bounded family either.
The tail t_n=1/(n+1) fails every fixed-window strict contraction, while
[[theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_index|L12958's compactness and plateau argument]]
would force such a contraction from any bounded source-one family.

The exact evidence checks coefficients, every row, endpoint values,
integrals, source roots and energy lower bounds for h=1 through 12.
The argument above handles all h. The sequence is not a literal
shortcut carry sequence; no positive integer admits it here. It shows
that real positivity and persistent negative fitted roots, by themselves,
do not pay coefficient size. Native literal arithmetic might give an
additional height bound, but none follows from this sign information.
