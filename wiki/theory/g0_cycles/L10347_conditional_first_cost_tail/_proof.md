---
name: theory/g0_cycles/L10347_conditional_first_cost_tail/_proof
desc: An explicit exponent-seven-sixths abc hypothesis bounds the first-descent cost beyond a constant-dependent threshold.
tags: []
sources: []
created: '2026-10-29T23:48:52Z'
updated: '2026-10-29T23:48:52Z'
---

# theory/g0_cycles/L10347_conditional_first_cost_tail/_proof

***

Put t=b+e, h=2^(e-1)-1 and A0=3^(a+1)r. Since b>=1 and v>=1,

    A0=2^(e-1)(2^(b+1)v-1)+1>3*2^(e-1),
    v<4*3^a*r/2^t,
    3^(b+1)v+1<4*3^b*v.

Consequently 3^5<2^8 gives

    U<64*27^(a+b)/(2^(6a+3e)*r^7),
    U^5<2^(30+24t-39e-6a)/r^35.                    (1)

Let g=gcd(A0,h). Divide A0+h=2^t v by g to obtain a coprime positive
triple. Its radical is at most 6*r*h*v/g: use 3r, h/g and 2v as
respective radical bounds. The assumed exponent-7/6 inequality gives

    2^t v<=kappa*(6*r*h*v)^(7/6)*g^(-1/6)
           <=kappa*(6*r*h*v)^(7/6).

Raise to the sixth power and use h<2^(e-1) and the displayed v bound:

    2^(7t)<kappa^6*3^(a+7)*2^(7e+2)*r^8,
    2^(35t)<kappa^30*2^(8a+35e+66)*r^40.             (2)

Raising (1) to power 35 and substituting (2) to power 24 yields

    U^175<kappa^720*2^(2634-18a-525e)/r^265
           <=kappa^720*2^(1584-18a).

Thus U<1 if a>=88+40*log_2(kappa). The proof uses no first-cone or
least-residue restriction. It is conditional on the stated abc bound.
No numerical kappa is supplied, and the finite range below the threshold
has not thereby been checked. This is not a proof of all of L10343,
an implication from U to abc, or a hardness classification for U.

Negative offset changes the sign of h; offset q replaces it by qh;
multiplier five changes the powers and the shift. The argument and its
constant are for the literal positive unit equation only. The trivial
unit cycle has no positive ascent run.
