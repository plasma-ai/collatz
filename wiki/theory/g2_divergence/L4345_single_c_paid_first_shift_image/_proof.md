---
name: theory/g2_divergence/L4345_single_c_paid_first_shift_image/_proof
title: Complete single-C return image and minimum original price — proof
desc: |
  Complete argument with original coefficient prices, full content and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Complete single-C return image and minimum original price — proof

***

Use shifted coordinates z=x+1>=2 on one ordinary positive shortcut orbit.
An E branch maps an even state y to 3y/2; a C branch maps an odd state y
to (y+1)/2. The complete prefix P_t=(a_t,E_t) satisfies
P_t(z)=2^t z_t, starts at (1,0), is multiplied by three at an E branch,
and receives (0,2^t) at a C branch. In the formulas below the uppercase
E denoting a normalized evaluation is a scalar, not a prefix deposit E_t.

Use P_t=(a_t,E_t), P_t(z)=2^t z_t. Fix T, y=z_T, and rho_t=2^(S-t).
The coefficient kernel is sum v_t z_(T+t)=0. Its first shifted row is

    F=(A,2^L E-z A),
    A=sum rho_t v_t a_(T+t+1),
    E=sum v_t z_(T+t+1), L=T+S+1.

Original price is B=sum rho_t abs(v_t). Genuineness means v_S odd,
equivalently A odd. A first failure at one means E!=0. These conditions are
kept together with the full content; an image determinant is not substituted
for the content of F.

## 1. Complete paid parametrization on E^e C E^r C

Suppose this is the actual word from T, with e,r>=1. Write

    y=2^e q, u=3^e q, w=(u+1)/2=2^r p,
    S=e+1+r, v=z_(T+S)=3^r p,
    M=2u-1, N=2v-1,
    Delta=3^(r+1)-2^(r+1), h=3^(e-1),
    c=gcd(M,N)=gcd(M,Delta)=gcd(N,Delta).

The q and p here are positive odd integers. The local prefixes through S
have only one C deposit. Compressing the two E blocks shows that every
initial evaluated root has a unique scalar s with local initial row
s(1,-y), and its coefficients satisfy exactly

    sum_(j=0)^e 2^(e-j) 3^j v_j = p s,
    sum_(j=0)^r 2^(r-j) 3^j v_(e+1+j) = -q s.          (P1)

Put b=v_e and d=v_S. The three integers s,b,d all have the same parity;
conversely (P1) is solvable for every triple with that common parity. Indeed,
after prescribing an endpoint, divide its difference from the right-hand
side by two, and use gcd(2^(m-1),3^(m-1))=1 in each block of length m.
Thus no integral preimage has been discarded. A genuine row has all three
odd. Its first-shift normalized image is

    A=3 a_T k,
    k=s-2h(2^(r+1)b+3^r d),
    E=-(M b+N d)/2.                                    (P2)

These follow directly by writing every E branch as multiplication by three
and replacing it at the two C columns. In particular, E is a multiple of c.
The identity 2^(r+1)N-3^r M=Delta gives the reverse integral lift. Set

    t=2^(r+1)b+3^r d.

For any odd k and any E in cZ, select an odd t satisfying

    N t = -2*3^r E mod Delta.

There is one residue class modulo Delta/c, an odd modulus. Within its odd
class t=t0+2(Delta/c)j, put

    b=(N t+2*3^r E)/Delta,
    d=(-M t-2^(r+2)E)/Delta,
    s=k+2h t.                                           (P3)

Both b,d are odd integers. Solve the two blocks (P1), giving an actual
original coefficient vector. The same construction with even parity covers
the other class. Consequently the COMPLETE normalized image, including its
three-primary part, is the rectangular lattice

    J = (3 a_T Z) x (c Z).                              (P4)

This proves more than its index 3 a_T c. It also keeps the genuine class
explicit. For E!=0 every row in this class has first failure one, and

    g=gcd(3 a_T k,E),
    primitive row = (3 a_T k/g, (2^L E-z*3 a_T k)/g),
    precision=L+v2(E),
    Q=2^(L+v2(E))*g/(abs(3 a_T k)+abs(2^L E-z*3 a_T k)). (P5)

Here g is odd and is the ENTIRE content, not merely the 3-part. At E=0 the
row is an exact source-zero line and is excluded from the integer consumer.

## 2. A two-sided bound for the MINIMUM original lift price

For an admissible genuine target (k,E), define

    mu=M/(2^(r+3)h),
    H_y(k,E)=y+abs(k)+abs(E-mu*k).

There are positive constants C_-(e,r), C_+(e,r), independent of T, y, the
target, and the source, such that the minimum original price over ALL
preimages of (3a_T k,E) obeys

    C_- H_y(k,E) <= B_min(k,E) <= C_+ H_y(k,E).          (P6)

This is a norm comparison, not an asserted exact minimum for the displayed
representative.

For the lower bound, take any preimage and its s,b,d in (P1). Its price gives

    q abs(s) <= 3^r B,
    2^(r+1) abs(b) <= B, abs(d) <= B.

Since s is odd, y<=2^e 3^r B. Also

    abs(k) <= [3^r+2h(1+3^r)] B.

Eliminating t between (P2) and (P3) gives the exact identity

    E-mu*k = -mu*s-Delta*d/2^(r+2).

Since 0<mu<3q/2^(r+2), this gives

    abs(E-mu*k) <= (3^(r+1)+Delta) B/2^(r+2).

Adding these bounds proves (P6)'s lower side for every integral preimage.
The reciprocal of the sum of the three displayed constants is one explicit
choice of C_-.

For the upper bound, choose t in (P3) by centering s=k+2h t, rather than
centering t. Its allowed s have step 4h Delta/c, so

    1<=abs(s)<=2h Delta/c.

Then the preceding exact identity and t=(s-k)/(2h) give

    abs(d)=O_(e,r)(y+abs(E-mu*k)),
    abs(b)=O_(e,r)(y+abs(k)+abs(E-mu*k)).

To make the block solution quantitative, for a block of length m prescribe
endpoint d_m and total N_m with the correct parity. Put
R=(N_m-3^m d_m)/2. If m=1 its remaining coefficient is R. Otherwise choose
a balanced residue c_(m-1) solving

    3^(m-1)c_(m-1)=R mod 2^(m-1),

and set c_0=(R-3^(m-1)c_(m-1))/2^(m-1); the other nonendpoint
coefficients are zero. This has weighted price
O_m(abs(N_m)+abs(d_m)+1). Apply it to N_m=p s and -q s, keeping the
first block's original multiplier 2^(r+1). Since p,q=O_(e,r)(y), this
proves the asserted upper side. It is an explicit integral lift algorithm.

At a pd anchor e<=V, the following E run satisfies 3r<=5e+2, so both
constants in (P6) can be bounded in terms of V alone. Positivity and the
ordinary integer root s are used in the lower bound. No assertion about
arbitrary 2-adic sizes is being made.

## 3. Source pullback is the cost-sensitive slope difference

Write eta_T=E_T/2^T and a_T z/2^T=y-eta_T. The slope giving zero constant
coordinate in the FULL original row is

    gamma_T=3 a_T z/2^L=3(y-eta_T)/2^(S+1),
    mu=3y/2^(S+1)-1/(2^(r+3)h).

Their difference is

    mu-gamma_T=3 eta_T/2^(S+1)-1/(2^(r+3)h).             (P7)

Thus a small normalized image index is not a cost estimate in the original
source coordinates. The price of a target near E=gamma_T k includes its
distance from E=mu k, and hence the original prefix deposit. At T=0,
eta_T=0; replacing a fixed source at large T by a varying source with T=0
loses this term. Equation (P7) is exact, and no limit or positive rate is
being used to supply nonvanishing.

As a calibration, every sufficiently high primitive precision is attainable
in the genuine complete image. For N0>=L take odd p0 near 2^N0/z and use

    k=c p0, E=3 a_T c 2^(N0-L).

The full row is 3a_T c*(p0,2^N0-z p0), with EXACT content 3a_T c,
first failure one, and primitive precision N0. Its Q approaches z from
below as N0 tends to infinity (unless equality is possible at a power-of-two
seed). Formula (P6) pays its preimage. This is a conditional calibration at
one finite bank, not an unbounded supplier and not a contradiction to the
integer consumer. It also shows why an arbitrary finite coefficient box
does not compute a global maximum.


## Scope and controls

A pd anchor T has d_T=v2(z_T) and satisfies
3d_(T+j)-2j<=3d_T for every j>=0. In this word d_T=e and
d_(T+e+1)=r, which proves the stated 3r<=5e+2. The result applies
when the next contracting run has length one. It does not by itself
force that return class cofinally, nor any unbounded quality.

For C(y)=(y-1)/2 the block argument has signed deposits, M=2u+1,
N=2v+1, and the sign-reversed Delta identity. The signed fixed point
z=0 has vanishing prefix form X and no finite first-C anchor.
For multiplier five retain the shifted lattice z=3x+1=1 mod 3;
the powers, Delta and slope all change. These local image calculations
do not exclude the signed or quinary cycles. The finite evidence checks
both coordinates and their full gcd in those controls as well.
