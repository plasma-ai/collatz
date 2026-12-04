---
name: theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue/_proof
title: "The period-radius carry is a canonical closing residue"
desc: "At radius m-1 the raw numerator lies below the context modulus, and the full carry is the negative canonical residue modulo the original closing divisor."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# The period-radius carry is a canonical closing residue

***

Set K=1551848006402113504948370330097145984603738386486617026684794267558205,
a=3^266 and b=2^422.

Retain the entire period in the context. For a complete binary word w of length m, at any cut put

    a_i=3^(266+w_i), b_i=2^(422+w_i),
    P=product a_i, Q=product b_i, D=Q-P>0,
    S=sum_(t=1..m) (product_(i=t..m-1) a_i)
                      *(product_(i=0..t-1) b_i).

The raw closing equation is D*Z=K*S. The radius j=m-1 window is taken
from the periodic word, and its exact modulus at the cut is

    M=2*P*Q/3^w_0.                                 (4)

Indeed the forward part contains all m dyadic exponents. Its past part
contains all but the current ternary exponent, in addition to the fixed
3^266 source factor. This formula retains the period and its wrap.

There is an unconditional uniform enclosure of the RAW numerator:

    S/(P*Q)
      =sum_(t=1..m) 1/[(product_(i<t) a_i)*(product_(i>=t) b_i)]
      <=sum_(t=1..m) a^(-t)*b^(-(m-t))
      <a^(-m)/(1-a/b),

and therefore, using w_0<=1 and a>1,

    0<K*S/M < 3*K/[2*a^m*(1-a/b)]
             <=3*K*b/[2*a*(b-a)] < 2^-189.          (5)

The final bound is an exact integer comparison; K has 230 bits. Neither (4) nor (5) uses the qualified
logarithm estimate, a period bound, or a finite census.

Let Z=p/q in lowest positive terms, g=gcd(D,K*S), so q=D/g and
p=K*S/g. Since D is prime to six, q is a unit modulo M. The closed
rational value satisfies the context congruence. Equation (5) gives
0<p<M. If rho is the least context representative, this forces

    q*rho=p+M*k,   0<=k<q,   gcd(k,q)=1.            (6)

The lower bound follows because q*rho-p>-M, and its being a multiple
of M forbids a negative value. The upper bound uses rho<M. The gcd
follows by reducing (6) modulo q, since p and M are units there.
For the full weighted carry of L10125,

    C_(m-1)=(K*S-D*rho)/M=-g*k,
    -D<C_(m-1)<=0,
    gcd(D,C_(m-1))=g.                              (7)

In particular a hypothetical ordinary cycle has ALL its phases at
zero carry already at radius m-1. Conversely C_(m-1)=0 forces q=1,
hence all phases ordinary by the held cyclic normalization. This is
stronger than selecting an unspecified sufficiently large radius at
one minimum, but it has not supplied strict negativity.

There is an exact way to see where the repair stops. Equations (4)-(7)
give the canonical complete-divisor formula

    R=(-K*S*M^(-1) mod D),  0<=R<D,
    C_(m-1)=-R,   rho=(K*S+M*R)/D.                 (8)

The inverse exists because M is supported at two and three. Conversely
the last expression in (8) lies in [0,M) by (5), and has the required
context residue, so it is exactly rho. Thus the period-radius carry
is the negative canonical residue of the SAME full numerator modulo
the SAME full closing divisor. Strict C_(m-1)<0 is exactly D not
dividing K*S. It is not a second independent congruence or a new
prime-power restriction.

This repairs the false fixed-radius sign supplier: the nonpositive
sign is TRUE at the radius m-1 tied to the complete period, even
though L10125's fixed-radius closed controls have both signs. The
missing strictness is OPEN for the original constants and is equivalent
to ordinary exclusion in this binary family. It is not shown false.

Raw numerator enclosure alone cannot justify strictness in a changed
system. With the same slopes but K'=b-a, the word A has the ordinary
fixed point Z=b, exact valuation422, D=b-a, S=b, M=2*a*b and rho=b.
Here K'*S<M and the complete carry is zero. This is an exact
changed-offset control, not a counterexample for the stipulated K.
The constant-specific sufficient estimate in (5) need not hold for
K'; the direct enclosure does. Therefore only the passage from
enclosure/nonpositivity to strictness is contradicted by this control.

First tests: all 139 phases of 23 complete positive words pass (4)-(8),
their exact CRT comparison, all denominator gcds and the raw numerator
margin. They include 00011,0^21 11,0011011,01011010,A^7 B^4, and every
positive-closing primitive binary necklace through length six. The
formal-zero-resultant word is included without canceling its physical
period. The changed-offset fixed point passes with C=0. These tests
check the identities; they are not offered as a search proving
nonintegrality of all words.
