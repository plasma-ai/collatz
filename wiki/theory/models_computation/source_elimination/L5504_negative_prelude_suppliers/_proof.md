---
name: theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/_proof
desc: "Explicit denominator clearing, a native negative preimage, rank contraction and a finite protected comparison interval."
tags: []
sources: []
created: 2026-10-27T18:35:00Z
updated: 2026-10-27T18:35:00Z
---

# theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/_proof

***

This proves [L5504](_index.md) at author standing. Let T use x/2 on
even inputs and (3x+1)/2 on odd inputs. These formulas also define the
native map on rationals with odd denominator, using their residue modulo
two. Actual source and companion values are positive integers throughout.

## Original equation and the denominator guard

Use the original equation from L5501 in the following explicit form:

    X0=2845774708859980, H=3r, r>=24,
    3^7*X0+3^40*l=2^(H+9)*v'+295, l>=0,
    K0=805175+3*2^19*l, n=2^36*K0-5,
    R=rho(n)=n+1=(3*2^(H+64)*v'-C)/3^40,
    C=2^64+51079351815574102148.

Here v' is positive odd and prime to three. It lies in one fixed unit
class modulo3^40. The source has value27*2^H*v'-7 at clock64.
In particular 2^H*v'=1 modulo3. Also

    24*(2^64-3^40)>C

proves R>3*2^H*v' whenever H>=3 and v'>=1. Every selected label
below that bound is compared against this same R.

Write beta=p/(D*3^q0) in lowest terms, with p odd and D positive and
prime to six. Negative p is allowed. Let q=max(1,q0), let k be the
least nonnegative integer with D<=2^k, and let j be the residue of
D*beta modulo2^k in [0,2^k). For k=0 put j=0. Then

    w(z)=(D*z-j)/2^k,       alpha=2^H*w(beta)

has alpha in Z[1/3], with 3^q*alpha an integer. On the guard
L=v2(v'-beta)>=k, w(v') is an integer. Since j>=0 and D<=2^k,
one also has w(v')<=v'. The original ternary class fixes w(v') modulo
three; division by2^k in this assertion is legitimate modulo three.

Denominator clearing is part of the original-label formula, not a change
of the source. Its binary cost k will remain in the comparison horizon.

## A compiled negative preimage

Choose c in {1,2} so that

    tau=1-c*(3^q*alpha)*2^(-q)

is a unit modulo three. Such a choice exists: if the displayed product
without c is zero modulo three both choices work, and otherwise one
of the two makes that product equal to two.

The powers of two give every unit class modulo3^q. Here is the
elementary justification. The order modulo three is two, and binomial
expansion inductively gives

    v3(4^(3^(q-1))-1)=q.

Consequently the order of two modulo3^q is exactly2*3^(q-1), which
is the number of units. Equivalently, each lifting step tests the three
exponents e, e+d, e+2d, where d is the order at the preceding level.

Choose an exponent e with 2^e=tau modulo3^q. Increasing it by
multiples of2*3^(q-1) preserves this congruence. Define

    xi=2^q*(1-2^e)/3^q-1,
    B=c*alpha-xi.

The congruence makes B an integer. Take e large enough that e>=q+2
and B>=1. The rational xi has native word O^q E^e ending at -1:
its plus-one coordinate has valuation q, after the q odd steps it is
-2^e, and exactly e even steps give -1.

One further residue choice ensures the original rank is uncompressed.
Let a be the fixed residue of c*2^H*w(v') modulo three. Require
B!=a+1 modulo three. When e increases by one full order, B changes by

    2^q*2^e*(2^(2*3^(q-1))-1)/3^q,

which is nonzero modulo three. Three successive choices therefore
give all residues for B; at least two avoid the forbidden one.
These increases preserve e>=q+2 and B>=1. All constants are chosen
from the center and the original congruences, independently of v'
within the stated guard.

## Native positivity, eligibility and contraction

Set m=c*2^H*w(v')-B and Delta=v'-beta>0. Its difference from xi is

    m-xi=c*D*2^(H-k)*Delta.

Its binary valuation is M+v2(c), where M=H+L-k. Agreement modulo
2^b gives agreement of the first b native letters: each branch has
odd numerator slope and divides the difference by two. Thus, if
M>=q+e+1, m has native word O^q E^e. Its endpoint satisfies

    Y+1=c*D*3^q*2^(H-k-q-e)*Delta.

This is a positive even integer, so Y is positive odd. Reversing the
native letters from positive Y shows that m and every preceding value
are positive; an inverse odd step at an integral positive input is
positive. The residue choice gives rho(m)=m+1, and B>=1 gives

    rho(m)<=c*2^H*w(v')<=2*2^H*v'<R.

The canonical rank of odd Y is at most Y+1. Put
gamma=3^q/2^(q+e)<1/4. The same word, now evaluated from m, gives

    Y+1=gamma*(m+1)+1-2^(-e).

The positive odd m cannot be one, whose first even run has length one;
here e>=3. Hence m>=3, and

    rho(Y)<=Y+1<(m+1)/4+1<=(m+1)/2.

This is a decrease of this selected companion's rank. It is not a
decrease between two arbitrary successive selections for the source.

## The protected comparison interval

Let sigma_0=27*2^H*beta-7 and let sigma_t be its native rational
orbit. Write o(t) for the number of its first t odd letters and
E_sigma(t)=t-o(t). The original source differs from sigma_0 by
27*2^H*Delta, of binary valuation H+L. The companion differs from
xi by a number of valuation at least M. Therefore, for
q+e<=t<=M, both native evaluations have the exact forms

    T^(64+t)(n)=27*3^o(t)*2^(H-t)*Delta+sigma_t,
    T^t(m)=c*D*3^(t-e)*2^(H-k-t)*Delta-1.

Since c*D/2^k>=1/2, the condition E_sigma(t)>=e+4 implies

    (c*D/2^k)*3^(E_sigma(t)-e)>=81/2>27.

When sigma_t<=-1, both the coefficient and constant comparisons
give T^(64+t)(n)<=T^t(m). These are literal comparisons of the
same positive original integers, with their actual clocks.

If a specified rational shadow enters a specified negative periodic
orbit whose values are all at most -1 and whose period has an even
letter, there is a finite t0 after which both comparison conditions
hold. Thus every sufficiently deep original guard has a protected
interval t0<=t<=M. The premise is checked by its finite rational
word and cycle; no assertion about all rational or negative orbits
is used. The construction also applies to rational cycles whose
denominator contains primes other than three, because D was cleared.

Every required exact finite binary class has infinitely many compatible
positive original lifts by the Chinese remainder theorem with the
fixed class modulo3^40. These originals vary. The argument does not
identify a rational or adic shadow with one fixed positive original.

## Exceptions, mass and controls

The conditions v'>beta and M>=q+e+1 are part of the guard. The
positive integers v'<=beta form a finite exceptional range when beta
is positive. Insufficient binary precision excludes finitely many
valuation levels, generally containing infinitely many originals;
those families are not discarded. The comparison ends at M even if
the rational shadow continues. A new center can require a much larger
e, and no uniform bound on e or global decreasing source parameter
is proved.

A comparison is not a merger. It cancels no signed terminal flux
and deletes no source mass. The same original atom4/R^2 remains
until a literal absorbing certificate is supplied. A complete sequence
of such guards would still need unbounded actual normalized companion
clocks, or a strict rank decrease across its actual companion switches.

All guards use the literal plus-three branch. The original begins with
OO at n=3 modulo4; both3x-1 and5x+1 send that n first to an even
integer and fail the second O. The complete control cycles through5
and17 for3x-1 and through13 and17 for5x+1 retain positive mass.
Negative rational centers here guide finite positive paths only; they
are never substituted for those positive control orbits.
