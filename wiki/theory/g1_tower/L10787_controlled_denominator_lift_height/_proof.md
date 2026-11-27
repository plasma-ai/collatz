---
name: theory/g1_tower/L10787_controlled_denominator_lift_height/_proof
desc: |
  A positive square lift with controlled denominator has cubic height loss; full coprime cancellation is exactly primary-only preservation.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10787_controlled_denominator_lift_height/_proof

***

The stronger version covers both choices of new factor. Let x=2^e>=64,
s,epsilon,rho in {-1,1}, c,c'>=1 integers, and

    F=c x^2-s x+s epsilon,
    F'=c' x^4-s x^2+s rho.

Require the old exact bit to be eta in {0,1}:

    c(x+epsilon)-s>0,  v2(c(x+epsilon)-s)<=1.              (B0)

If positive integers D,G satisfy

    D F'=G F^2,  1<=D<=x/64,

then

    c' >= x^3/(1152 D^3).                                (B1)

No prime-divisibility assumption is needed for this height theorem. For
transferring q-primary precision additionally require q prime to D.

Proof. Since F is odd, expand F^(-2) modulo x^4. The identity forces

    G = D g mod x^4,
    g = s rho +2s rho epsilon x
        +[s(3rho-1)-2c rho epsilon]x^2
        +[s epsilon(4rho-2)-6c rho]x^3.                  (B2)

Thus G=s rho D mod x. If s rho=-1, G>=x-D. If s rho=1, the candidate
G=D is impossible modulo x^2, since the next term is 2epsilon D x and
0<2D<x. Hence G>=x+D in that case. In particular G>=x/2.

Condition (B0) excludes c=1, s epsilon=1: its old bit is e. Therefore
c>=2 or s epsilon=-1. If 12Dc<x, the polynomial in (B2) has

    D x^3 <= Dg < (3/4)x^4       when rho=-1,
    -(3/4)x^4 < Dg < 0           when rho=1.

For rho=-1, its x^3 coefficient is 6(c-s epsilon); at the allowed minimum
c it is at least 6, and g increases with c. This gives g>=x^3.
An upper bound is
(6c+6)x^3+(2c+4)x^2+2x+1; 12Dc<x and D<=x/64 make D times this
less than (3/4)x^4. For rho=1 the leading coefficient is
2s epsilon-6c<=-4. Increasing c decreases g, so g<0; the absolute
upper bound (6c+2)x^3+(2c+2)x^2+2x+1 gives the stated lower bound.
Thus in both cases every positive G in the residue class is >=D x^3.

One also has

    c' >= c^2 G/(4D).                                    (B3)

For s=1 use F>=(c/2)x^2 and the positive remaining term in
c'=(G F^2/D+s x^2-s rho)/x^4. For s=-1 use F>=c x^2 and
G/D>=32; the subtracted term is <1. If 12Dc<x, (B3) is at least
x^3/4. Otherwise c>=x/(12D) and G>=x/2, giving (B1).

At the new exponent 2e, [[theory/g1_tower/L10786_extended_repunit_clock_selection/_index|L10786 bounds the new coefficient endpoint]] for any native large-depth admission,
with either excess parity and either factor, by

    c'<9721 x^2 (10e)^14.

Consequently a controlled-denominator lift can be admitted only if

    D^3 > x/[1152*9721*(10e)^14],                         (B4)

unless D>x/64 already. Thus every fixed D, every D polynomial in e, and
more generally D=2^o(e), fails eventually. Denominators exponential in e
remain outside this exclusion. The new depth and its new clock must still be
chosen; doubling e does not itself make d unbounded.

**False without the old bit:** for the negative sign, epsilon=rho=-1,
c=D=1, there is the exact family

    F=x^2+x+1,
    G=2x^2-2x+1,
    c'=2x^2+2x+3,
    G F^2=c' x^4+x^2+1.

At x=4096 this violates (B1): c'=33562627 and 1152 c'<x^3. Its old
bit is v2((x-1)+1)=12, not 0 or 1. This is a counterexample to the
overextended height assertion, not to (B0)--(B1), and not a cycle.



## Primary-only preservation

Let q be prime and write F=q^a C with q not dividing C. For a proposed positive F', the least denominator
after reducing G/D is

    J=F^2/gcd(F^2,F').                                    (C1)

There exists a q-free D with D F'=G F^2 if and only if
v_q(F')>=2a. In that event J divides C^2, and taking D=C^2 is equivalent
to exactly q^(2a) dividing F'. Thus a fully flexible denominator makes the
same primary-only congruence; it supplies no small coefficient.
Intermediate divisors of C^2 remain a possible selector, subject to (B4).

This also gives a necessary cofactor scale for any successful primary-square
transfer. If J<=x/64, (B4) and J<=C^2 imply

    C^6 > x/[1152*9721*(10e)^14].                         (C2)

If J>x/64, then C^2>x/64 already. In particular a bounded or subexponential
coprime cofactor C cannot supply arbitrarily large native admissions through
this square transfer. This is a statement about that transfer, not about
arbitrary arithmetic coefficients or arbitrary cycles.
