---
name: theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_proof
title: "Odd power heads with at most three odd steps to the first 1: proof"
desc: "For odd m>=1, the first-hit word of 3^m-1 uses at most three odd letters exactly when m is 1 or 3."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Odd power heads with at most three odd steps to the first 1: proof

***

Write T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
All logarithms below are natural. Every valuation is of a nonzero integer.

## The first two odd letters

The cases m=1 and m=3 have native first-hit words E and EOEEOEEE.
Suppose m>=3 is odd and put a=v2(m+1). The first even run has
length one. The first odd step and its following even run give

    d=(3^(m+1)-1)/2^(a+2),

an odd integer, since v2(3^(m+1)-1)=a+2. If d=1, the two
positive even integers 3^((m+1)/2)-1 and 3^((m+1)/2)+1 are
powers of two differing by 2; they must be 2 and 4, giving m=1.
Thus d>1 and the native second odd step occurs. Its value is

    y=(3^(m+2)+c_a)/2^(a+3),    c_a=2^(a+2)-3.

Here the complete prefix is EO E^a O. A pure-even tail from y
would require

    2^n-3^(m+2)=c_a

with positive n. Bennett's Proposition 2.1 (printed page 900),
specialized to bases 2 and 3, gives at most one positive exponent
pair for positive c except c=5 or 13. The pair (a+2,1) is already
a solution for c_a. For a>=3 it is therefore the only pair and
cannot have second exponent m+2. For a=1 or 2, Theorem 1.1 and
the two explicit pairs exhaust the exceptions:

    c=5:  (n,K)=(3,1),(5,3);
    c=13: (n,K)=(4,1),(8,5).

Only the last pair gives m>=3, namely m=3. Thus m>=5 cannot
terminate using at most two odd letters.

## Third-odd terminal equation

Now m>=5, b=v2(y), and the odd part y/2^b is greater than 1.
The third odd step is forced and has value

    y3=(3^(m+3)+C_ab)/2^(a+b+4),
    C_ab=2^(a+2)*(3+2^(b+1))-9=3c_a+2^(a+b+3)>0.

A first terminal with exactly three odd letters requires

    2^n-3^K=C_ab,    K=m+3,    n=a+b+c+4,    c>=0.       (1)

The proof excludes this equation only for the native a and b.
It does not treat freely chosen exponent words as one orbit.

## Published p-adic bound with all field parameters

Use Yu, Theorem 1 and definitions (1.2)--(1.10), printed pages
338--339. Its p=2 assumption requires a field containing a cube
root of unity. Take F=Q(zeta_3), of degree d=2. The prime 2 is
inert because X^2+X+1 is irreducible modulo 2. Hence e_p=1,
f_p=2, q=3, u=1, kappa=2, theta=2 and Phi(p)=3 in Yu's notation.
The valuation of a rational number at this prime is its ordinary v2.

Choose alpha_1=3, alpha_2=-c_a, exponents m+2 and -1,
and B=m+2>=7. Both algebraic numbers are units at 2 and

    Xi=-3^(m+2)/c_a-1 != 0,
    ord_p(Xi)=a+b+3.

The modified heights are log 3 and log c_a. The source's
omega_3(2)<=1 is enough; no Kummer-independence improvement is used.
With n=2 in that theorem, its constant is at most

    C_Y=8552448*exp(2)*(4+log 6)/(log 2)^3
       <29*9*32768*9*6*(27/8)=1558683648<2^31.

The strict estimates used here are exp(1)<3, log 6<2 and log 2>2/3.
Consequently, for H=log(m+2)>3/2,

    a+b+3 < 2^31 log 3 log(c_a) H
            < 2^32(a+2)H < 2^34 H^2,                 (2)
    log C_ab < 2^35 H^2.                            (3)

Indeed a<3H/2, a+2<3H, and C_ab<2^(a+b+5).

## Published real bound and the initial cutoff

Since c_a<=4m+1<3^(m+1) and 2^(a+b+3) divides
3^(m+2)+c_a, we have

    C_ab <= 3^(m+2)+4c_a < 7*3^(m+1) < 3^K.

Equation (1) gives 2^n<2*3^K<4^K, so n<2K. Set

    Lambda=n log 2-K log 3=log(1+C_ab/3^K)>0.

Apply Matveev's Corollary 2.3, printed page 1219, over Q,
with two logarithms, A_1=log 2, A_2=log 3 and degree D=1.
These A_j exceed 0.16 and meet (2.4). The corollary permits
B*=max(n,K)<2K in place of B. Its constant
C_1(2,1)<=2^(6*2+20)=2^32 and A_1*A_2<2 give

    log Lambda > -2^33*(1+log(2K)).

Since Lambda<C_ab/3^K, (3) implies

    K log 3 < log C_ab+2^33*(1+log(2K)) < 2^36 H^2.

For the last estimate, 1+log(2K)<H+3<3H and H>3/2 suffice.
Thus m<2^36 log(m+2)^2. The function t/log(t+2)^2 is increasing
for t>=2^48; at t=2^48, log(t+2)<49 and 49^2<2^12.
It follows that

    m<2^48.                                         (4)

## Complete exact reductions after the cutoff

By (4), a<=48 and j=m+2<=2^48+1. For each a=1,...,48,
there is a unique odd representative 0<j_a<2^62 satisfying

    3^j_a+c_a == 0 (mod 2^64).

The odd powers of 3 modulo 2^64 are precisely the residues
congruent to 3 modulo 8, and -c_a is such a residue. This follows
from v2(3^(2^s)-1)=s+2 for s>=1 and the resulting order 2^62.
Start with j=1 at precision 3. For h=3,...,63, keep j if it
already solves the congruence modulo 2^(h+1); otherwise add 2^(h-2).
That addition toggles exactly the new bit. The 48 exact lifts give

    min j_a=199831408717818437 > 2^48+1.

Every full congruence and range comparison is recomputed by the evidence,
with the complete root table retained as a witness. Thus the actual j
cannot have valuation at least 64. Hence a+b<=60 and

    C_ab<2^65.                                      (5)

Let alpha=log 3/log 2 and B=2^48+3. Rational interval arithmetic
using 180 terms of

    log x=2*sum_(r=0..179) z^(2r+1)/(2r+1)+remainder,
    z=(x-1)/(x+1),
    0<remainder<2*z^361/(361*(1-z^2))

at z=1/3 and z=1/2 proves the following exact inequalities.
For

    (p0,q0)=(83130157078217,52449289519716),
    (p1,q1)=(683381996816440,431166034846567),

the determinant has absolute value 1, q0<=B<q1,
E0=q0*alpha-p0>2^-60 and E1=q1*alpha-p1<0.
These inequalities alone suffice; no floating-point logarithm or
uncertified continued-fraction oracle is needed.

For any integers n,K with 0<K<q1, unimodularity gives
(n,K)=r(p0,q0)+s(p1,q1) with integers r,s.
If s=0, K>0 forces r>=1. If s>=1, K<q1 forces r<=-1.
If s<=-1, K>0 forces r>=1. In the last two cases rE0
and sE1 have the same sign. Therefore

    |n-K*alpha|>=E0>2^-60.

The actual K=m+3<B<q1 satisfies this bound. Since log 2>1/2,
Lambda>2^-61. Together with (5) and Lambda<C_ab/3^K this gives
3^K<2^126. The exact integer inequality 3^80>2^126 implies
K<80, hence m<77.

For each of the 36 odd m=5,7,...,75, compute a, c_a, y, b and
y3 by the displayed integer formulas. The odd part of y3 exceeds
1 in every case. The evidence retains all 36 rows and recomputes
them, checking the native prefix identity as well. Thus none has
a pure-even tail after its third odd letter. This excludes all
remaining candidates and completes the proof.

## Warrant and scope

The source statements used here are recorded in the linked library cards
on the claim index. They were checked as statements; their published
proofs are not reconstructed here. The local proof and finite reduction
are author-recorded, with no independent tier implied.

The positive native carries, their actual valuations and the real size
of one positive integer are essential. The auxiliary quadratic field is
only the field required by Yu's bound. It does not substitute a 2-adic
orbit for the given integer. The control maps have different carries,
and this proof supplies no termination theorem for either control map
or for arbitrary odd counts under 3x+1.
