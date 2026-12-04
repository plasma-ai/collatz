---
name: theory/models_computation/L12542_normalized_affine_image_criterion/_proof
desc: "Normalized affine spacing is h/(D gcd(h,M)); endpoint geometry and fixed-modulus oddness remain separate."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/models_computation/L12542_normalized_affine_image_criterion/_proof

***

Fix a finite actual source-affine family H_i with integer full numerators
N_i=D H_i(m). Set h=gcd_i N_i>0. Assume the affine module has rank two,
as in L12535. Its values before normalization form (h/D)Z. For M smooth
and prime to D, retain the actual numerator congruence M | sum c_i N_i.
Then

    {sum c_i N_i : M divides sum c_i N_i}
       = hZ intersect MZ = lcm(h,M)Z,
    eta_M = h/(D gcd(h,M)).                         (Z1)

This is exact: Bezout gives all of hZ, and intersecting that group with
MZ gives the displayed subgroup. Write g0=gcd(rho_0,D). The source recurrence

    2^e_i rho_(i+1)=3rho_i+D

and gcd(D,6)=1 show gcd(rho_i,D)=g0 for every rotation. For each native
block numerator sigma=(rho_s+D)/2^k, gcd(sigma,D)=g0 as well. Unit rows
have numerator D. Thus g0 divides h, and since gcd(g0,M)=1 it also divides
h/gcd(h,M). On the ordinary branch g0=D, so eta_M is an integer at least
one. Every endpoint-small homogeneous function has point value zero, and the
odd endpoint coset is empty.

The modulus restriction cannot be dropped. Dividing the terminal coordinate
x=1 by two gives the fake image 1/2 if the numerator congruence is forgotten.
Nor can one use powers of three blindly on native 5x+1 controls. On the
complete control (13,33,83), D=3 and -5*13+2*33=1. Its full numerator is 3;
dividing by M=3 would give 1/3 and even satisfies the raw numerator congruence,
but gcd(D,M) is not one and there is no native literal division-by-three
compiler. Native multiplier-p controls use M=2^s p^t, with gcd(D,2p)=1.
Native normalization therefore uses its own multiplier.

For any rational affine lattice L, m in J=[l,u], and point image eta Z,
let its primitive point-zero function be lambda(t-m), lambda>0. Put
R=max(m-l,u-m). Convexity gives

    endpoint-small nonzero image implies eta<1.   (Z2)

Conversely, choose F in L with F(m)=eta and adjust it by an integer multiple
of lambda(t-m) so its slope has magnitude at most lambda/2. Therefore

    eta+lambda R/2<1 implies a nonzero endpoint-small image.  (Z3)

These prove the endpoint criteria. With the coordinate t=x_0 and a unit, h=g0
and lambda=D/g0, so g0<D gives a certificate on every sufficiently short
interval about m. Costs and the actual prescribed full interval remain
additional obligations, not consequences of g0<D.

For example the actual (1,2,2) source has m=23/5. The module Zt+Z has
eta=1/5. On J=[4,6], the two endpoint values are integers, so the strict
square contains only the zero function. On [459/100,461/100], t-4 fits
and is nonzero at m. Point gcd data alone does not decide fixed-interval
counts. In particular, “positive height can enter only through the gcd” is
too broad as a statement about endpoint selection.

At the same source, take L=Z(2t)+Z(2), M=1, and the short interval just
given. F=2t-10 has value -4/5 and both endpoints strictly inside (-1,1),
so C>Z. But all full numerators are even, and N=1 modulo 2 has no solution.
To repair a nonzero homogeneous-band witness N/(DM), divide further by
2^v2(N/M), replacing M by M*2^v2(N/M). The endpoints only shrink and the
new numerator coset is odd. The native compiler pays the extra division.

These are criteria and constructions, not a prohibition on proving an
inequality from positive complete closure. The fact that a proposed
inequality would prove nonintegrality is precisely its intended implication;
it does not refute that inequality or exhaust methods for proving it.
## A nonzero-certified boundary form

For any positive native coordinate x=rho/D with rho and D odd, set
F=x-2 floor((x+1)/2). It lies in [-1,1) and is nonzero since its
full numerator is odd. Its magnitude equals one precisely when x is
an odd integer. A literal unit gives mass at most 1+Ucost*(x+1).
This replaces a zero condition by a boundary condition, without forcing
strictness on an ordinary source. Nonzero certification alone does not
rule out all such families.

The criteria identify necessary arithmetic and sufficient endpoint
conditions. They do not rule out a future estimate using complete positive
source closure. Universal ordinary-source forcing remains open.
