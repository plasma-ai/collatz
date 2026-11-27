---
name: theory/g1_tower/L3351_source_root_cofactors/_proof
desc: Cofactor normalization and signed transport retain the original bank; neighboring current-value pencils return to a source approximant.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:10:00Z
---

# theory/g1_tower/L3351_source_root_cofactors/_proof

***

## Current-value conversion

Use [[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350's full source and original bank]],
put r=a/2 and define

    W(q)=(Y+f(q))/(1-rq),
    W_m=r^m(Y+S_m), S_m=sum_(i<=m)f_i r^-i.

At an actual integer bank W_m=2^J_m V_m is integral. The recurrence
is W_0=Y+f_0 and W_m=rW_(m-1)+f_m. A source pair in K_n has root
Y exactly when C+YP vanishes at q0=1/r. Thus

    C+YP=(1-rq)D, deg D<n,
    Pf-C=(1-rq)(PW-D),
    PW-D=O(q^(2n)).

Conversely the latter relation gives the source pair by
C=(1-rq)D-YP. This is an invertible correspondence, retaining the
bank, source coefficients and weights. By
[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348's rank-two evaluation]],
the root denominator space has dimension one. A change of series has
not divided any content or paid a coefficient norm.

## Cofactor identity and complete denominator

Let M have rows k=n,...,2n-1 and columns l=0,...,n, with entry
W_(k-l), and set K_l=(-1)^l det(M without column l). The vector K
annihilates M. Reverse the columns, obtaining the rectangle W_(i+j),
0<=i<n, 0<=j<=n, and append the row (1,r,...,r^n). Subtract r
times column j-1 from column j, from right to left. The appended row
becomes (1,0,...,0); the other columns become f_(i+j). Expanding
at the appended row and accounting for reversal gives

    a^n sum_l K_l(2/a)^l=epsilon_n 2^n h_n,
    epsilon_n=(-1)^(n(n+1)/2).

The right side is nonzero. Hence M has row rank n, and its cofactor
polynomial normalized by epsilon_n 2^n h_n has image (1,-Y).
Call that polynomial p_n. The associated C is [p_n f]_(<=n).

When W is integral, t_n=gcd_l K_l divides 2^n h_n by the displayed
identity. The coefficients K_l/t_n are coprime. Consequently the exact
common denominator of p_n is

    |e_n|, e_n=epsilon_n 2^n h_n/t_n.

Since f is integral, C has no additional denominator. Membership in
the complete odd saturation is therefore equivalent to clearing only
the two-part of this denominator. The primitive root multiplier is

    c_n=2^v2(e_n),
    odd(e_n)=odd(h_n)/odd(t_n).

The ratio on the right is a paid odd denominator. It cannot be
discarded merely because the cofactor polynomial has coefficient
content t_n. This computes the same root multiplier as the Hermite
formula in L3350.

Set omega_l=2^l a^(n-l) and N=M diag(omega_l^-1).
Cauchy--Binet gives

    det(N N^t)=sum_l K_l^2 / product_(j!=l)omega_j^2,
    E_n(p_n)^2=(2a)^(n(n+1)) det(N N^t)/(4^n h_n^2).

This is a positive global formula. It provides no estimate for the
cofactor vector relative to h_n, and its positivity is not positivity
of the Hankel minors of W.

## Signed normal-cut transport

For completeness, let pi,sigma be a reduced source approximation-module
chart at a normal cut n, with residual orders 2n+j and 2n respectively,
j>=1. The next normal cut is n+j. Write

    rho_pi=q^(-2n-j)(P_pi f-C_pi),
    rho_sigma=q^(-2n)(P_sigma f-C_sigma),
    T=(rho_sigma/rho_pi) mod q^(j+1).

Both leading residual coefficients are nonzero. The next reduced chart,
up to a nonzero rational coefficient normalization lambda, is

    sigma'=q^j pi,
    pi'=lambda(q^j sigma-T pi).

One can verify the module update without a determinant asymptotic.
At order N, a basis r0,r1 with discrepancies delta0!=0,delta1 has
next-order basis q r0, r1-(delta1/delta0)r0: the new coefficient
condition says that the multiplier of r0 plus (delta1/delta0) times
the multiplier of r1 is divisible by q. Iterating to the next normal
cut gives the displayed quotient T. The normal Hankel determinant
excludes a lower-degree solution and ensures a nonzero contact
determinant. Normalization lambda must remain in all image formulas.

Put w=w_n, tau=a^j T(q0), D=det(w(pi),w(sigma)), and
Lp=L_Y(w(pi)), Ls=L_Y(w(sigma)). Then

    w_(n+j)(sigma')=2^j w(pi),
    w_(n+j)(pi')=lambda(2^j w(sigma)-tau w(pi)),
    D_next=-lambda 4^j D,
    p_n=(Ls P_pi-Lp P_sigma)/D.

Substitution cancels lambda and proves the exact update

    p_(n+j)=(q^j/2^j)p_n
      +[Lp/(4^j D)](2^j T-tau q^j)P_pi.

The correction factor vanishes at q0. The correction alone generally
does not belong to the next Pade space: its residual cancels the
missing equations of the shifted old term. Thus injectivity of the
new image does not make the correction zero.

The embedding P -> q^j P/2^j is isometric for both weighted norms.
Writing h for the correction, its energy identity is

    E_(n+j)(p_(n+j))^2-E_n(p_n)^2
      =2 <q^j p_n/2^j,h>_(n+j)+E_(n+j)(h)^2.

These terms telescope across cuts with the same embeddings. They
cannot be made unsigned without an additional estimate.

## Exact actual-bank failures of unsigned repairs

For seed 27, Y=28 and f=q^2+2q^7+4q^8+8q^10+..., the root lifts
at consecutive normal cuts 2 and 5 are

    p2=-7+16q^2,
    p5=-1+2q-4q^2+4q^3+2q^5.

Both root multipliers equal one. Their correction and squared norms are

    h=p5-q^3 p2/8=-1+2q-4q^2+(39/8)q^3,
    E_2(p2)^2=8065,
    E_5(p5)^2=437689,
    E_5(h)^2=473850,
    2<q^3 p2/8,h>_5=-44226.

In particular, bounding the correction by the next root norm is false
even after the complete primitive-root normalization. At cuts 7 to 8,
the root multipliers are again one, the squared norms are
191291401/6241 and 17081725, and twice the cross term is
3875073850/6241>0. The cross term has neither fixed sign nor vanishing
value. At cuts 8 to 9, c_8=1 and c_9=2, but

    4*(4538757937/32041)<17081725.

Even the primitive-root energy can decrease. These counterexamples
refute the stated shortcuts, not an H1-specific bound on a paid signed
sum or on the global cofactor ratio.

## Neighboring W pencils and their source meaning

Set H_n(Y)=det(W_(i+j)(Y))_(i,j<n). Since the Y part has rank one,
H_n(Y)=A_n Y+B_n. Factoring r^i from row i and r^j from column j gives

    H_n(Y)=r^(n(n-1))det(Y+S_(i+j)).

[[theory/g1_tower/L3163_three_phase_cofactor_content/_index|L3163's general affine-Hankel identity]]
says that the neighboring resultant of the latter pencil is the square
of the difference Hankel determinant. Here
S_(m+1)-S_m=f_(m+1)r^(-m-1), so that determinant is r^(-n^2)h_n.
The external powers multiply to r^(2n^2), proving

    A_(n+1)B_n-A_n B_(n+1)=h_n^2.

All coefficients lie in Z[1/2]. For integer Y it follows that

    gcd(oddnum(H_n(Y)),oddnum(H_(n+1)(Y))) | odd(h_n)^2,

where oddnum is the odd part of a reduced numerator. This controls a
common divisor of neighboring values, not an individual value and not
a useful rate after primitive coefficient normalization.

There is a more precise identification. Apply the same right-to-left
column operation to H_n. It becomes

    det[W_i,f_(i+1),...,f_(i+n-1)]_(0<=i<n).

Let d_i be its signed first-column cofactors, put P_l=d_(n-1-l), and
C=[Pf]_(<=n-1). The cofactor relations give
Pf-C=O(q^(2n-1)). Expanding W_i=r^i(Y+S_i) in the first column gives

    2^(n-1) H_n(Y)=a^(n-1)(Y P(q0)+C(q0)).

If h_(n-1)!=0, this is the unique higher-contact direction at normal
cut n-1. Thus the W pencil does not create an independent source
direction. This identification is only with the full odd-index source,
not with the original nonlinear three-phase moments.

For a nonzero pencil, divide A_n,B_n by their full rational common content to obtain
coprime integers an,bn. At the same integer bank Y=Y2, let
m_n=v2(an Y2+bn), allowing infinity at a zero value. If
|an|Y+|bn|<2^m_n, the integer value must be zero. Two such neighboring
inequalities contradict h_n!=0. This is a conditional exclusion;
the individual primitive-size inequalities remain unproved cofinally.

Positivity of W does not repair that estimate: at seed 27 it begins
28,42,64,96, with consecutive two-by-two Hankel minors 28 and -64.
Generally f_k>0 and f_(k+1)=0 give minor -f_k W_k<0. Nor does W
automatically save odd part: H_2(28)=28 has odd part seven, while
h_2=-1 has odd part one. Negative finite primitive margins likewise
do not refute a cofinal assertion.

The conversion, resultant, cofactor identity and signed update hold
for a=5 and eta=-1. At a=5 retain the admissibility Y=1 modulo three.
At a negative offset the W coefficients need not be positive. None
of the algebra alone supplies a coefficient estimate specific to 3x+1.
