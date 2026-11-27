---
name: theory/g1_tower/L10788_distinct_repunit_product/_proof
desc: |
  Distinct repunit quadratics multiply at the correct coefficient scale, while two explicit central families fail primary precision.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10788_distinct_repunit_product/_proof

***

The following identity is exact for s=+1 or -1. Let x=2^e, choose integers
a>=1 and j, and put

    b=(2x+1)a-(s+1)(x+1)+j x^2,
    c=ab-2s a+s+1+s j(1-x),
    P_+=a x^2-s x+s,       P_-=b x^2-s x-s.

If b,c>0 then

    P_+ P_-=c x^4-s x^2-1,                               (E1)
    P_--(2x+1)P_+=R_j,
    R_j=j x^4-(s+1)x^3+(s-1)x^2-2s x-2s.                (E2)

This is a unit-coefficient return polynomial at the new exponent 2e and
new factor sign rho=-s. It is not a square, a direct norm power, or a
claimed cycle. For q=3 or 5 its exact available precision is

    v_q(P_+P_-)=v_q(P_+)+v_q(P_-),
    min(v_q(P_+),v_q(P_-))<=v_q(R_j) if R_j!=0.            (E3)

After (E1), the new bit is v2(c(x^2-s)-s), the new excess is 4e+eta,
and the new clock, M, W, bank congruence and full decoder are still required.

## The central cancellation j=-1

Natively take a=x/2+1, b=x/2-1. Then

    c=x^2/4-2,

so the coefficient is O(x^2), the scale of the new native upper cap, and
eta=0. This really escapes the repeated-square coefficient-height bound.
It does not prove admission under the exact W.

It fails primary precision for every e>=4. Modulo three, R_-1=-x is a
unit. Modulo five, its values at x=1,2,3,4 are 3,2,2,1, all units.
Thus at most one factor is divisible by the natural prime q=3 or 5.
Both factors lie strictly between 0 and x^3, so

    q^v_q(P_+P_-) < x^3.

At any new clock M=Q^u/q^k>H/q^k>=x^4/q^k. For three,
q^k<=3e<x at e>=4; for five the cut is zero when e is odd, otherwise
5^k<=5e/2<x. Hence M>x^3, contradicting the required divisibility.

For the negative-three control take a=b=x/2 and j=-1. Then c=x^2/4+1,
rho=1 and eta=1. The factors differ by 2, so cannot both be divisible
by three; k=v3(x^2+1)=0. The same size-versus-primary argument excludes
this control family. A successful control construction was not required;
these are generalized multiplier polynomials, not ordinary Collatz cycles.

## The shared primary factor at j=-2

On the native side choose a=x+2, b=3x, giving

    c=3x^2+6x-4,
    R_-2=-2(x+1)^2(x^2-x+1).                             (E4)

The coefficient still has the O(x^2) height and eta=0. The common primary
part is now real: at e=5 both P_+ and P_- have valuation 2. However

    3^v3(R_-2) <=27e^2.

For even e the valuation is zero. For odd e it is exactly
2(1+v3(e))+1, since v3(x^2-x+1)=1. Also max(P_+,P_-)<3x^3, so (E3)
gives

    3^v3(P_+P_-) <81e^2 x^3.

Every new clock requires M>x^4/(3e). The inequality
2^e>243e^3 holds for all e>=22: check e=22 and
2*22^3>23^3, then use the decreasing successive ratio. Thus this repaired
central family also fails primary precision throughout e>=22. This is a
complete tail for the displayed a,b,j, not for all j=-2 or all products.



The new clock and primary modulus are those of
[[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785's seed interface]],
at exponent 2e, factor rho=-s and the computed bit eta. The elementary
inequality H<Q^u used above follows from its signed clock and A>=2.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|changing-factor selection]] remains open;
the two displayed families do not exclude every choice of a and j.
