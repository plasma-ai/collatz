---
name: theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price/_proof
title: "L11411: Proof"
desc: "A periodic or eventually periodic finite prefix gives a positive integer state sum and a price at its actual original."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11411: Proof

***

Use the finite-extension identity of
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|L11408]].
A reduced periodic recurrence is a monic integer divisor of x^L-1
for some period L. All its roots are roots of unity. The real roots
contribute positive factors at rho=p/q>1, and conjugate pairs
contribute positive squared moduli. Therefore

    0<P(rho)<=(rho+1)^D,    ||P||_1<=2^D.

Extend the digits by the stated periodic sequence for real evaluation
only. Absolute convergence lets P annihilate its tail T_j, so
S_0(P)=xi P(rho)>0. The actual admitted N digits give N-D zero
rows and q^(N-D)|S_0(P). Hence

    q^(N-D)<=S_0(P)<=(Z_0+1)((p+q)/q)^D,

which is the first assertion. The zero sequence has P=1 and D=0;
the same divisibility argument applies directly.

For eventual periodicity, c=x^t-x^s kills the first N-t rows.
Actual positive native states strictly increase, so
S_0(c)=Z_t-Z_s>0 and q^(N-t)|S_0(c). The envelope
Z_t<=(Z_0+1)rho^t-1 gives

    q^(N-t)<=Z_t-Z_s<(Z_0+1)rho^t.

Multiplication by q^t proves the strict second price. Every source
and divisibility assertion uses only the observed endpoint N.
At a negative reflected source xi can vanish; for the 9/8 all-one
fixed point Z=-1 it does vanish. Thus the positivity step does not
transport to the negative cycle control.
