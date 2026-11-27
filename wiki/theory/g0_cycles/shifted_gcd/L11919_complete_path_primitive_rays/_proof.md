---
name: theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays/_proof
title: "Proof: Primitive rays for complete same-radius paths"
desc: "A complete small-offset source strip has at most one primitive ray; all future and height conditions remain exact, while its reduced denominator is conserved."
tags: []
sources: []
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T15:40:00Z
---

# Proof: Primitive rays for complete same-radius paths

***

Use the [claim page](_index.md) conventions. The complete congruences and
their adjacent transport come from
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]].

## One source and every future input

For odd d, both the ternary past and dyadic future residues scale by d.
For the last exact valuation, d*2^s=2^s modulo 2^(s+1); backward affine
substitution preserves the scaling through every earlier future input.
The past affine congruences scale as well. The CRT therefore gives
rho_d=d*R modulo L. Since L>M_0, the initial zero requirement is exactly
(1), with a unique least extended residue. The hypothesis d<=Dmax<b
also retains positivity of the prescribed past: each inverse row is integral
by its ternary congruence, has exact valuation 422 or 423 because z-d is
odd, and is positive since the current positive source is at least b>d.
Induct backward through all prescribed rows. Future positivity follows from
the positive affine maps. The determinant calculation below itself needs
only its displayed strip and size conditions.

Let P_l,Q_l,U_l be the prefix products and intercept. Each endpoint is

    z_l=(P_l*z+d*U_l)/Q_l.

The complete extended context already supplies integrality and every input
valuation through the last needed future. Thus all zero endpoints are
exactly the simultaneous inequalities

    0<P_l*z+d*U_l<Q_l*M_l,  0<=l<=t.             (4)

No independent future choice or arbitrary graph edge replaces these conditions.
For d=C, the same source Z=5z satisfies the physical source equation
Z=2^17*(3^82*u+N) from the research owner. Its full ternary base and
K=2^17*N+50005*3^82 give integral u=2 modulo 243; Z>=5b makes u positive.
The same reasoning applies at each retained phase.

## A unique primitive ray

For two points of (1), the integer

    d_1*h_2-d_2*h_1=(d_2*z_1-d_1*z_2)/L

has absolute value below Dmax*M_0/L<1. It is zero. Reducing the common
fraction h/d gives (2); all multipliers are odd because the offsets are odd.
Primitivity here is in (d,h). When d shares a factor with three it need
not mean gcd(d,z)=1, since L is divisible by three.

The continued-fraction assertion follows from

    0<R/L-eta/delta=zeta/(delta*L)<1/(2*delta^2).

For completeness, the elementary approximation criterion follows from the
convergent recurrence. Consecutive convergents p_n/q_n and p_(n+1)/q_(n+1)
have determinant of absolute value one, errors of opposite sign, and
decreasing error magnitude. Expressing an integer pair (p,q) in that basis
shows that 0<q<q_(n+1) implies |q*x-p|>=|q_n*x-p_n|: coefficients with
opposite signs add the error magnitudes, while nonnegative coefficients
using the second basis vector give q>=q_(n+1).

Choose n with q_n<=delta<q_(n+1). If eta/delta differs from that convergent,
its determinant with p_n/q_n is a nonzero integer but is bounded by

    (q_n+delta)*|delta*x-eta|<1,

a contradiction. If x is rational and its last convergent denominator is
already at most delta, a distinct eta/delta has distance at least
1/(delta*denominator(x))>=1/delta^2, also impossible. This proves the
criterion, including numerator zero. Equality to x would give zeta=0,
which (1) forbids.

The exact inequalities a>b/2 and C<2^228<b/2 give 2*(b-a)<b and 2*C<b.
One appended dyadic exponent therefore gives L>2*Dmax*M_0 for both caps.

## Intermediate height and extension

Affine homogeneity makes every phase at scale g equal to g*zeta_l with
offset g*delta. Applying (4) gives exactly (3). The stricter original-K
condition is 5*g*zeta_l<M_l and gives the stated replacement floor.
Because g is odd, every exact dyadic valuation is unchanged by scaling.
Hence the primitive source and all its eligible scales have at most one
next A/B input. A next valuation outside {422,423} kills every scale;
an allowed valuation still has to pass the endpoint height condition.

## Conserved denominator

For a fixed actual-C source z, write R_t,L_t for successively extended
offset-one residues. They satisfy

    R_(t+1)=R_t+k_t*L_t,  L_(t+1)=B_t*L_t,
    0<=k_t<B_t,  B_t=2^(422+x_appended).

Put h_t=(C*R_t-z)/L_t. Since z<M_0<=L_t, one has 0<=h_t<C and

    B_t*h_(t+1)=h_t+C*k_t,
    h_(t+1)=B_t^(-1)*h_t modulo C.               (5)

The exact C is prime to six and each L_t is a product of powers of two
and three. Hence gcd(h_t,C)=gcd(z,C), proving the conserved denominator.

For adjacent extended contexts define c_i^(1) by the offset-one carry
equation, with boundary factors A_i=3^r(x_left), B_i=2^s(x_new_future).
Substitute z_i=C*R_i-L_i*h_i and the analogous next expression into the
physical map. The result is

    B_i*h_(i+1)=A_i*h_i-C*c_i^(1),
    h_(i+1)=A_i*B_i^(-1)*h_i modulo C.           (6)

Both factors are units modulo C, so the gcd and primitive offset remain
unchanged. This agrees with gcd(z_(i+1),C)=gcd(z_i,C) along the ordinary
trajectory. When delta=1 the reduced numerator is zero throughout.
The error z/(C*L_t) shrinks with every extension; neither it nor the
conserved denominator supplies an escape bound.

## Controls and finite checks

At d=b-a the all-A source z=b persists. Changed-offset cycles 01, 00101
and 001011 retain their complete periodic futures and have constant
primitive offset while their continued-fraction indices move in both
directions. Their offsets exceed C. Native 3x-1 and 5x+1 cycles also
satisfy the generic reconstruction after enough future inputs. Thus the
generic geometry alone does not distinguish the positive-three target.
The actual exponents, small C and original physical qualification are
retained; further arithmetic is needed to bound lifetime.
