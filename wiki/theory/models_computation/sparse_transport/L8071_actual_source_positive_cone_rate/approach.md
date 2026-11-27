---
name: theory/models_computation/sparse_transport/L8071_actual_source_positive_cone_rate/approach
title: "All-height positive-cone selection on an actual source"
desc: "All-height positive-cone selection on an actual source."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# All-height positive-cone selection on an actual source

***

## Conditional consequence and the exact missing rate

The actual code has a fixed negative rational 2-adic target beta=s/t with
odd t and height h_beta=max(|s|,t). L8069 gives a strictly negative cleared
integer for every positive-sign form, with

    2^(63J)<=h_beta A^d(||P||_1+||Q||_1).

The proposed limsup contradicts this at a sufficiently large order, since
h_beta is fixed. A sufficient bound is M_r<=C(n)2^(c r) at arbitrarily
large r, with c<189-80 log_2 3 and C(n) fixed along that original.
L8069 proves eventual cone existence along an unbounded sequence of orders,
but supplies no such norm bound. L8070 shows why bounded-alphabet geometry
alone cannot supply it. No strictly weaker-than-C classification is made.

## Two tested constructions

The binary contact matrix has r rows and 2r+1 columns. A Cramer basis for
its rational kernel span has total form norms at most
F=(2r+2)(r+1)r^(r/2), by the elementary determinant bound. When two
evaluated forms are independent, combine them with integer coefficients
A^d(P_v(q)-Q_v(q)) and A^d(Q_u(q)-P_u(q)). The result has equal nonzero
evaluations, made positive by a common sign, and norm at most 2 A^d F^2.
That explicit construction's guaranteed surplus is
63(3r+1)-4r log_2 A-1-2 log_2 F, whose linear part is negative. This is an
inadequate upper bound, not a lower bound for the best binary form.

A more precise direct selection target uses epsilon_0=1. Then E(q)>=1
and, for contact J>d,

    |Q(q)E(q)-P(q)|<=||Q||_1 q^J/(1-q).

Thus Q(q)>2||Q||_1 q^J/(1-q) implies P(q)>0. The bound is proved by
bounding every remaining convolution coefficient by ||Q||_1. For a
later first 1 use E(q)>=q^k. A fixed shift does not change the original
source atom. The elementary rational lower bound |Q(q)|>=A^-d, when
nonzero, is far too small to prove this relative denominator condition.

The four length-64 complete originals in the evidence are each kept fixed
at r=1,2,4,8,12,16. Their full saturated kernels yield positive forms at
all sampled orders; the direct sufficient condition holds for all four
at r=8,12,16. At r=16 the total norms are 54,40,33,24. The corresponding
source-adjusted margins remain negative, respectively -3130,-3129,-3000,
-3063 bits. No existing finite source is falsely excluded.

## What is still required

Prove simultaneous short coefficient norm and sufficient positive
denominator evaluation on the full integer kernels of a fixed actual code,
or find another source-specific selection argument with the stated surplus.
Fixed norm, automatic parity lifting, primitivity and independent endpoint
smallness are not substitutes. This would exclude infinite balanced-pair
paths qualitatively; it would not automatically bound the cost of every
exit, every later reset or every unequal-time merger. Full positive exit
occupation remains the separate convergence-equivalent open supplier.
