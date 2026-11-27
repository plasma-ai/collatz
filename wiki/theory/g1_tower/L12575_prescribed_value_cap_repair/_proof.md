---
name: theory/g1_tower/L12575_prescribed_value_cap_repair/_proof
title: The complete prescribed-value cap fiber — argument
desc: |
  The literal m3 control requires multiplier nine and has exact original-value fiber minimum 350, while a different selected class costs 8/3.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# The complete prescribed-value cap fiber — argument

***

This proves [[theory/g1_tower/L12575_prescribed_value_cap_repair/_index|L12575]] at author standing. All displayed finite prices concern the complete coefficient arrays and the original source.

Put rho=2/3, d=m-1 and N=2m-2. For an integer series F=sum c_k z^k, write s_k=[z^k]F^2. The native lattice Lambda_m consists of integral A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^N). Its full weighted norm is sum_(j,a)|P_j[a]|rho^a. For an integer C put I_m(A)=3^(m-1)A(rho,-C). A form is selected when this value is nonzero; an absent selected minimum is infinity.

For an integral polynomial D define

    T_D A(z,X)=A(z,X-D(z)).

This is an integral automorphism, with inverse T_(-D), and

    (T_D A)(z,F+D)=A(z,F),
    ||T_D A||_w <= (1+||D||_w)^2 ||A||_w.             (C1)

All three coefficient arrays are

    P2'=P2,  P1'=P1-2DP2,  P0'=P0-DP1+D^2P2.        (C2)

The shears compose by adding D. Thus the cost of all deposits in a complete
prefix is bounded by (1+||F_prefix||)^2, not a product of separately paid
losses. Under the distinct-state mass estimate this is polynomial in m.
For example X-F_prefix is an ambient selected form at every positive C,
with polynomial weighted norm and full prefix contact.

**Broken step:** (C2) need not satisfy the native caps. Small weighted mass
does not repair the missing high-degree cancellations, nor ensure that an
old head is integrally liftable. Also
T_D A(rho,-C)=A(rho,-C-D(rho)); source escape is not automatically preserved.
This is why the unbounded-degree cheap transport does not yet prove Q2-ESC.

## Prescribed heads

Take m=3, F_old=1+6z^2, D=8z^3, A=X-1-6z^2. Its norm is 14/3. The full
shear is X-1-6z^2-8z^3, norm 190/27 and contact four on F_new. It violates
the degree-two P0 cap. The full new high-row equation, with
P1=a+bz, P2=d+ez, is

    4a+3b+8d+6e=0.                                  (C3)

Thus a+2d=0 modulo three. The head (1,0) has **no** integral native lift.
This is failure of existence of the head-preserving repair, not merely of
one bad inverse matrix. Complete saturation does not add an absent head.

The strongest elementary repairs at this test are explicit:

    head (3,0): (-3+2z-18z^2)+3X-2zX^2,  norm 50/3;
    head (1,1): (-2+2z-18z^2)+X+(1-2z)X^2, norm 44/3;
    new direction: z(X-1)^2, norm 8/3, contact five.

The last form escapes every positive C. Thus allowing a new polynomial
direction repairs selection in this test more cheaply than restoring either
chosen nonzero head. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] checks the full arrays and prices.

## Prescribed original values

Allow the head to change, and add any captured correction to restore the
native caps while retaining a given ambient selected S. This is a genuine
whole-fiber problem, not a fixed three-vector pool. If
J=3^d S(rho,-C) is rational and I_m(Lambda_m)=g_m Z!=0, the least positive
multiplier making this fiber nonempty is exactly

    k=denominator(J/g_m) in lowest terms.             (C4)

After paying k, the native fiber is {A in Lambda_m:I_m(A)=kJ}. It is a
translate of the entire captured lattice. A complete HNF constructs it;
(B6)-(B8) describe differences between native lifts. A correction relative
to the higher-degree ambient kS uses its actual larger degree in (B8).
A finite HNF lift alone does not bound the fiber's minimum norm.

There is already a ternary price before those corrections. If
S=X-P, P>=0 coefficientwise, L=deg P, and
t=v3(3^L(C+P(rho))), then any integer k with kS(rho,-C) equal to a native
value must have

    v3(k)>=(L-d-t)_+,
    ||A||_w >= k(C+P(rho))/C^2 >= k/C.               (C5)

If L>=1 and 3 does not divide the last coefficient of P, t=0. At L=N-1 this forces
log2||A|| >= alpha(m-2)-log2 C, already much more than the desired gamma
exponent. This excludes a cheap value-preserving version at these orders;
it does not cover another selected value, another prefix, or coefficients
with additional ternary content. Full image content can increase k further.

**Entire affine fiber priced exactly at the m3 test.** The least positive
start with the completed literal prefix above is x0=230, C=231. Appending
the next odd letter is essential to ensure c3=8 is a COMPLETE even block;
the shorter parity prefix alone permits c3=24. For this fixed C,

    g_3=192,  S=X-1-6z^2-8z^3,
    3^2 S(rho,-C)=-6400/3,  k=9.

The minimum full norm in the entire fiber I_3(A)=-19200 is **350**,
although the scaled ambient seed has norm 190/3. One minimizer is

    P0=-39+46z-450z^2,
    P1=3+8z,   P2=36-54z.

For a proof of the minimum, parameterize every normal form by integers h,d,e:

    P0=-3h+d+(4h+e)z-18h z^2,
    P1=3h-2d+(-4h-2e)z,  P2=d+ez,
    I_3=-3(C+25)h+3(C+1)^2(3d+2e).                  (C6)

At C=231 the prescribed value says -4h+841(3d+2e)=-100. Therefore
h=25+841k. Since ||A||>=8|h|, a norm <=350 requires k=0, then
d=2s,e=-3s. The remaining norm is

    200+|2s-75|+|75-4s|+4|s|
          +(2/3)|100-3s|+(2/3)|100-6s| >=350.        (C7)

Choose the signed lower bounds of these five absolute values as at s=17;
their slopes cancel and their sum is 150. Equality holds at s=17,18.
This proves the entire-fiber minimum, not just a constructed upper price.

The same-prefix actual family C=2^r-25, r>=10, retains g_3=192 and k=9.
Indeed x0=C-1 is congruent to 230 modulo 256, so it has the same complete
eight-letter prefix 01100101. Every normal form has the parameterization
(C6), whose source-image gcd is 3 gcd(2^r,(2^r-24)^2)=192.
Writing t=3d+2e, its prescribed-value equation forces

    9t=8 mod 2^(r-6),
    |h| >= (2^r-48)(2^(r-6)-8)/9-27,
    ||A||_w >= (8/9)(2^r-48)(2^(r-6)-8)-216.        (C8)

This follows directly from (C6), since
h=(2^r-24)^2 t/2^r+27-512/2^r. In contrast z(X-1)^2 remains a native
escaping form of norm 8/3 at every one of these same-prefix positive sources.
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] checks the complete source, least multiplier, exact
350 witness, and family at r=10,12,16.

**Post-mortem.** Cheap ambient translation is proved. Head-preserving cap
repair can be absent. Preserving a chosen source value can impose unnecessary
ternary multipliers and large whole-fiber prices. Allowing the source value
and polynomial direction to change repairs the small test. The C28 full
module similarly repairs the captured pool, at its fully paid price.
These failures do not refute a bound with C-dependent constants, or the
cofinal actual-H1 supplier. They require the next operation to choose the
new source value together with the head and cap repair, rather than freezing
one value and estimating its inverse.

The captured correction formulas (B6)-(B8) used here are proved in [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_proof|the complete-lift argument]].
