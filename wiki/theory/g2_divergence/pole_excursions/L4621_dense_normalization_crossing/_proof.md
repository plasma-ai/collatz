---
name: theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing/_proof
title: "Two exact crossing families for dense-pole normalization — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Two exact crossing families for dense-pole normalization — argument

***

Use L4620's canonical output-zero normalization from
(d,B)=(r,65*3^r-64). Its shadow is -B/(49*3^d). While B>0, a negative
own-itinerary numerator at least halves, so the logarithmic estimate only
controls the time up to the first positive crossing or integer clearing.
The positive phase is not covered by that estimate.

## Complete first-crossing calculation

For r>=7 the first six input bits are111101, with successive B values

    73*3^(r-1)-32,
    85*3^(r-2)-16,
    103*3^(r-3)-8,
    130*3^(r-4)-4,
    65*3^(r-4)-2,
    73*3^(r-5)-1.

All are positive and their binary parities give the displayed bits.
The next bit is zero. If r is odd, the next two are00 and at time 9

    d=r-5,         B=(73*3^(r-5)-1)/8.

If r is even, the next two are10 and at time 9

    d=r-6,         B=(121*3^(r-6)-1)/8.

The even exponents r-5 or r-6 give the stated divisibility by 8; in the even-r
case the intermediate seventh-step quotient is odd. Thus the complete
forced prefixes are111101000 and 111101010. Both shadows at time 9 are in
(-1/3,0).

Set(c,delta)=(73,6) for odd r and (121,7) for even r, and j=r-delta.
Then j is positive odd and H=v2(c*3^(j+1)-1)>=3. Exactly H-3 more input
zeros make B odd. Its next odd branch crosses into(0,1/2), because the
preceding shadow is in (-1/3,0). Substitution in the exact recurrence gives

    t_cross=H+7,
    d_cross=j,
    p=((49*2^H-3c)*3^j+1)/2^(H+1).

There have been exactly delta input odd steps. The six smaller parameters
are direct finite cases; their normalization clears without crossing.
For example r=7 gives(H,j,p)=(4,1,53), and r=10 gives(3,3,49).
The first crossing leaves r-6 or r-7 denominator exponents, so it does not
clear most of the denominator.

## Exact positive problem and the guard that must survive

Once B=-p<0, write

    e=p mod 2,
    p'=(p+49*e*3^(j-e))/2,       j'=j-e.

While j remains positive, p is a nonzero ternary unit. Even input steps
therefore terminate, and exactly j further odd steps clear the exponent.
Let G(j,p) be the elapsed time and p_f its final numerator. At d=0 the
carry is -p_f, and L4620's specified closing table takes C(-p_f) more steps.
Therefore the exact gap is

    g_r=H+7+G(j,p)+C(-p_f).

The crossing retains the equality

    p*2^(H+1)=1+(49*2^H-3c)*3^j,

and hence the congruence p*2^(H+7)=64 mod 3^j. The equality is stronger and
fixes p for each r. A free ternary unit is not the same initial condition.

## Countercontrols to coarse replacements

A compact interval and reduced denominator alone give no2.5j bound on G.
Take p=2^M with M=floor(log2(3^j)). Then0<p/(49*3^j)<1/2 and the first M
steps are even; at least j further odd steps remain. M+j>2.5j for large j.
At j=1000, M=1584 and G(1000,1)=2024, so the full clearing time is 3608.
This is not a canonical crossing. Its power-of-two numerator is excluded
by the canonical unit guard when0<M+t-6<2*3^(j-1), since the order of 2
modulo 3^j is 2*3^(j-1). That order follows by induction from
v3(4^(3^k)-1)=k+1.

The unit congruence and the coarse negative-time bound still do not suffice.
Set

    j=513, r=520, M=813, t=819,
    p=the least positive inverse of 2^813 modulo 3^513.

Then0<p<3^j, p is a ternary unit, p*2^t=64 mod 3^j,
0<p/(49*3^j)<1/2, and 2^t<=65*3^r-64. Assigning seven preceding odd steps
has the required remaining exponent j=r-7. Nevertheless t+j=1332>1300,
so even the minimum possible remaining time exceeds 2.5r. Exact positive
clearing takes 1040 steps and ends at p_f=1303, giving1859 steps before
any closing policy, also greater than 2.8r+12=1468.

This countercontrol does not satisfy the canonical binomial equality or
its literal initial prefix. At r=520 the true crossing has H=6 and time 13.
No ordinary source paying the fictitious819-step past is supplied. Thus
neither this finite example nor the power-of-two family refutes a speed
bound on the exact two binomial families. Neither is an asymptotic barrier
to every bound with an arbitrary additive constant.

The owned exact replay computes r=1..1000 from the recurrence and the
retained closing certificate, checks the crossing formula and positive
reconstruction, and tests both countercontrols. The finite speed tests
pass, but the all-parameter inequality in L4624 remains open. The defining
65,49 and 3-power equations change for 3x-1 and 5x+1 as L4620's coefficient
checks show; generic rational clearing countercontrols are not cousin
exclusion arguments.
