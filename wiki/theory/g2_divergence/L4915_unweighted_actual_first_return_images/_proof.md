---
name: theory/g2_divergence/L4915_unweighted_actual_first_return_images/_proof
title: Proof of L4915
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4915

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

## Actual first-return parameters

Let y=2^e q, e>=1, q odd, be an actual positive shifted state. Put

    b=3^e, K=v2(bq-1)>=1, k=e+K,
    w=1+(bq-1)/2^K, L=2w-1, M=4w-3.

The actual first return is E^e C^K, ending at positive even w. These cases
cover EVERY positive-depth anchor, without an ECCE occurrence assumption.
The prefix pairs are

    P_j=(3^j,0),                    j<e,
    P_j=(b,2^j-2^e),                e<=j<=k,
    P_(k+1)=3P_k, b y-2^e=2^k(w-1).                   (P3)

For ANY initial zero F_0=s(1,-y), s odd, define
S=sum_(j<e)3^j c_j and c=c_k. Its complete first output satisfies

    a=s+2S+2bc, J=bc-2s(w-1),
    b F_1=(b a,-2^e a+2^k J+2^e S),
    b F_1(y)=2^k((w-1)a+J)+2^e S.                     (P4)

This follows from the E and C prefix recurrences, including the returning E.
Since |S|<=3^(e-1)B, precision at least k implies

    2^K divides S;
    if 3^(e-1)B<2^K, then S=0.                        (P5)

If S!=0 and v2(S)<K, the precision is exactly e+v2(S).
The head is retained at larger price, not discarded.

Every genuine initial zero in this entire first-return window obeys

    B>=y/(2^k-2^e)>(w-1)/3^e.                         (P6)

On cofinal depth-at-most-V anchors of a hypothetical DIV orbit, w tends
to infinity. Thus a fixed original-price budget cannot supply these roots
cofinally. This excludes only that bounded-price, first-window proposal.

## K>=2: complete exceptional image and paid preimages

For S=0 write s=b*rho, rho odd. The COMPLETE image is

    u=rho+2c, v=c-2rho(w-1),
    F_1=(b u,-2^e u+2^k v), u-2v=M*rho,
    h=F_1(y)/2^k=Lc-(w-1)rho.                         (P7)

Every odd rho and integer c occur. A lift at positions e,e+1,k-1,k is

    2rho(2w-1)+2c, -rho(2w-1)-c,
    -2rho(w-1)-2c, c.                                 (P8)

When K=2, coincident positions are added. Its coefficient sum is rho
and its dyadic moment is -2^k(w-1)rho. Put

    Rw=(2^K(w-1)+1)/(2^K-1).

The full preimage minimum on this slice satisfies

    B>=Rw*|rho|, B>=|c|,
    (w|rho|+|c|)/3 <= B_min <= (8w-5)|rho|+6|c|.        (P9)

The first failure is nonzero exactly when h!=0.

For the actual ORIGINAL prefix (a_T,E_T) from z, put

    m=b*a_T, C=b*E_T-2^(T+e), D=2^(T+k).

The full pair is (m u,C u+D v), with m z+C=D(w-1). For
g0=gcd(u,v), u0=u/g0, v0=v/g0, its ENTIRE odd content and quality are

    g=g0*gcd(m,C u0+D v0),                             (P10)
    Q=2^(T+k+v2(h))*g/(m|u|+|C u+D v|), h!=0.          (P11)

The second gcd is a power of three. Indeed gcd(u0,C*u0+D*v0)=1, since u0 is odd and coprime to v0
and D is a power of two. The remaining factor is exactly the gcd with
m, a power of three. Neither its multiplicity nor either source
coefficient is dropped.

Every primitive original pair (A,B'), A odd, at precision at least T+k
is represented after a paid odd scalar. Put q0=(Az+B')/D and

    lambda0=m/gcd(m,A), U0=lambda0*A/m,
    R0=L*U0-2lambda0*q0, d=gcd(M,R0),
    ell=M/d, lambda=lambda0*ell,
    u=ell*U0, rho=R0/d, c=(u-rho)/2.                   (P12)

Then (P8) pulls back to lambda(A,B'). All admissible positive scalars
are lambda times positive odd integers. This is an image theorem, not a
replacement of numerical content by image index.

If K is odd and 3 does not divide rho, then 3 does not divide h or g:
w=2 modulo3, L=0 modulo3, h=-(w-1)rho modulo3. Both qualifications
matter. The actual rows y=14,K=2,rho=1,c=1 and
y=6,K=3,rho=3,c=2 have three-divisible content.

## K=1: the complete image including the head

Write c_e=r. The last coefficient is forced to be c_k=-s q and
the early E aggregate is S=s(1+bq)-br. Put

    U=s-2*3^(e-1)*r, V=r-3q*s, M=2bq-1=4w-3.
    F_1=(3U,2^e V), 3q U+V=-M r.                      (P13)

Every initial zero has this form; every odd s and integral r has an
original lift. If m_e(S) is the minimum l1 price of expressing S with
1,3,...,3^(e-1), the exact price for this target is

    B_min=q|s|+|r|+m_e(s(1+bq)-br).                    (P14)

Truncated balanced ternary attains m_e. Replace a low digit d by its
representative d' in {-1,0,1}, and carry (d-d')/3. The inequality
|d|>=|d'|+|(d-d')/3| and the triangle inequality show that price does
not increase. The final representation is uniquely determined. For e<=V,

    q|s|+|r| <= B_min <= (5+V)(q|s|+|r|).              (P15)

For the original source use m=3a_T,C=3E_T,D=2^(T+e).
The full image is (mU,CU+DV), with normalized failure h in M Z.
For primitive (A,B') at this precision, put
lambda0=m/gcd(m,A), q0=(Az+B')/D. The least admissible odd scalar is

    lambda=lambda0*M/gcd(M,lambda0*q0).

Then U=lambda A/m, r=-lambda*q0/M,
s=U+2*3^(e-1)r give the target and charge it through (P14).
Thus first-return representation is supplied at arbitrary positive-depth
anchors. Useful height is not supplied.

The tests cover 12,360 general identities/price floors, 2,500 short-image
rows and 5,660 original-source scalar lifts, including actual prefixes.
