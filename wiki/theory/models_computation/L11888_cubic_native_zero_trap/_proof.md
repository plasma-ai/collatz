---
name: theory/models_computation/L11888_cubic_native_zero_trap/_proof
desc: "A zero cubic difference prevents six valid binary native digits; nontrivial mixed cubic differences are positive."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11888_cubic_native_zero_trap/_proof

***

For an arbitrary integer filter c with boundary mass
||(x-1)c||_1/2<=8, put h_i=c(E)f_i and z_i=c(E)delta_i. The exact recurrence
8h_(i+1)=9h_i+z_i has |z_i|<=8. Zero need not be forward absorbing:

    g_0=1927, e=10101,
    g=(1927,2168,2439,2744,3087,3473),
    c=(1,-3,3,-1), (h_0,h_1)=(0,-1).

Thus the mass-seven proof cannot simply change its bound to eight. This
finite counterexample does not refute exclusion by a mass-eight zero filter
on an eternal source. The general repaired exclusion remains unproved.

One backward fact holds for every mass-eight filter: h_(i+1)=0 implies h_i=0,
since 9h_i=-z_i and |z_i|<9. This alone supplies no zero entrance.

The cubic filter does have an exact stronger consumer. Set h=Delta^3 f and
z=Delta^4 e. Its forcing coefficients are (1,-4,6,-4,1), with extrema +/-8.
If h_i=0, a possible nonzero integral next h is +/-1 and requires the five
digits 10101 or 01010. After either pattern the next shifted forcing is
respectively -8 or -7, or 7 or 8. The quantities 9h_(i+1)+z_(i+1) are
respectively 1 or 2, or -2 or -1, none divisible by eight. The first escape
therefore precludes one further native digit.

There cannot be two consecutive zero h values on a positive native path:
then Delta^4 e_i=0. A binary five-tuple has this difference zero only when
it is constant: writing v=e_i+e_(i+4) and u=e_(i+1)+e_(i+3), its value is
v-4u+6e_(i+2). For a zero middle digit, equality forces u=v=0; for a one
middle digit, equality forces u=v=2. On a constant digit window,

    Delta^3 f_i=(g_i+e_i)/4096>0,

contradicting h_i=0. It follows that h_0=0 prevents a window of six valid
digits. In particular every positive binary native window of at least six
digits has Delta^3 f_0>=1. The seven positive ordinary roots from all four-digit cylinders provide finite checks: their maximal lifetimes are four, except 1927, whose lifetime is five. The proof does not depend on that enumeration.

There is a parameterized extension. For positive integers a,b,c,

    (E^a-1)(E^b-1)(E^c-1)f
      = S_a(E)S_b(E)S_c(E) Delta^3 f,
    S_d(x)=1+x+...+x^(d-1).

All coefficients on the right are positive over their interval of support.
If (a,b,c)!=(1,1,1), that support includes zero and one. The nonnegative
third differences cannot both vanish there, so the mixed difference is
strictly positive whenever its required native window exists. In particular
the dilated cubic (E^d-1)^3 has no zero entrance for d>=2.

The cubic repair closes this particular zero-filter consumer. It does not
construct an affordable cubic kernel on an arbitrary tape. In fact such a
fixed-degree kernel imposes very strong local digit conditions. It is not a
replacement for the all-source supplier.
