---
name: theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_proof
desc: Full-conductor norm identities, the cyclic boundary valuation, Parseval bounds and an exact three-interval size counterexample.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_proof

***

## Original conductor and its root

Let a_i>=1, r be the complete word length, A=sum a_i, gcd(r,A)=1,
D=2^A-3^r>1, and S_j=sum_(i<j)a_i. Retain

    C_0=sum_(j=0..r-1)3^(r-1-j)2^S_j,
    2^(a_i) C_(i+1)=3 C_i+D.

All C_i have the same gcd g with D. For integers u,v with ur+vA=1,
put Y=2^(-u)3^(-v) modulo D. Then Y^r=1/2 and Y^A=1/3.
The denominators are units since gcd(D,6)=1. Also Y-1 is a unit:
a common divisor of D and Y-1 would divide 2Y^r-1 and hence 1.

For a polynomial pair f,G in Z[X], the Sylvester adjugate gives
Res(f,G)=U f+V G with U,V in Z[X]. Thus evaluating a simultaneous
root modulo g shows that g divides the resultant. This uses the
complete original gcd, without replacing D by one of its factors.

## Band norm

The [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|common-J representation]]
has t=A-r, J subset {1,...,t-1}, and

    F_J(X)=1+(X-1)sum_(q in J)X^q
          =1+sum_intervals [l,d) (X^d-X^l).

Its full-numerator identity gives gcd(D,F_J(Y))=g. As 3Y^t=2,

    R_J=Res(3X^t-2,F_J) is divisible by g.

The binomial 3X^t-2 is Eisenstein at 2. F_J has constant term 1,
degree at most t, and leading coefficient 1 when nonconstant. It is
not a rational multiple of that binomial. Hence R_J is nonzero.

At every root xi of 3X^t=2, the nonzero monomials of F_J have distinct
2-adic valuations, with minimum 0 at the constant term. At 3 the
unique minimum is -deg(F_J)/t at the highest term. The product formula

    |R_J|=3^deg(F_J) product_(k=0..t-1)|F_J((2/3)^(1/t) zeta_t^k)|

therefore gives v_2(R_J)=v_3(R_J)=0. In particular gcd(R_J,6)=1.
These valuations can be taken in any splitting field with a chosen
extension of the corresponding prime valuation.

Reduce F_J modulo 3X^t-2 to coefficients f_q, 0<=q<t. This reduction
matters when its degree is t: the X^t term contributes 2/3 to f_0.
Discrete Parseval and the arithmetic-geometric mean inequality give

    S_J=sum_(q<t) f_q^2 (4/9)^(q/t),
    |R_J| <= 3^deg(F_J) S_J^(t/2).

For an ordinary source g=D, so D divides R_J. A strict upper bound
below D is a sufficient exclusion. No uniform such bound is proved.

## General rank-field norm and its boundary

Set e_j=Aj-rS_j. The ranks q_j=e_j mod r are distinct, and
e_j=q_j+r n_j. Let n_min=min n_j and m_(q_j)=n_j-n_min>=0. Define

    P(X)=sum_(q<r)2^(-m_q)X^q,
    K(X)=(X-1)P(X) modulo 2X^r-1.

The native identity 2^S_j 3^(-j)=Y^e_j shows that P(Y) differs from
C_0 by a unit modulo D. Thus gcd(D,K(Y))=g. Explicitly,

    kappa_0=2^(-m_(r-1)-1)-2^(-m_0),
    kappa_q=2^(-m_(q-1))-2^(-m_q),  1<=q<r.

Let H=max m_q, Q0=2^(H+1), d=deg K and R=Res(2X^r-1,Q0 K).
K is nonzero: if all internal differences vanished, all m_q would
be equal and the constant boundary coefficient would be nonzero.
The reciprocal of 2X^r-1 is, up to sign, X^r-2, which is Eisenstein.
Since d<r, R is nonzero. The same integral resultant identity gives
g|R, and g is odd, so g divides its positive odd part R_odd.

For nonzero coefficients define

    lambda_0=max(m_(r-1)+1,m_0),
    lambda_q=max(m_(q-1),m_q)+q/r,  q>0,
    L=max lambda_q.

The extra 1 at the cyclic boundary is essential. At any root xi with
2xi^r=1, the terms kappa_q xi^q have valuations -lambda_q. They
are distinct, because their fractional parts distinguish the ranks.
The unique minimum rule gives v_2(K(xi))=-L. Consequently

    v_2(R)=d+r(H+1)-rL,
    R_odd=2^(rL) product_(k<r)|K(2^(-1/r)zeta_r^k)|,
    R_odd <= 2^(rL) [sum_(q<r) kappa_q^2 4^(-q/r)]^(r/2).

Here rL is an integer. An ordinary source requires D<=R_odd.
This identity keeps arithmetic ranks; it makes no claim that they
are the actual successor order at arbitrary height.

Omitting the boundary 1 is false even on the native word (1,2,2).
It has D=5, C=(23,37,29), m_q=0, K=-1/2 and R=-1. The incorrect
L=0 gives an upper bound 1/8 for R_odd=1; L=1 gives equality.
When m_0=0 and L>=A/r+1, |kappa_0|>=1/2 already makes the corrected
upper expression at least 2^A>D. It supplies no exclusion there.

## A complete rational band profile escaping the size bound

Take r=306, A=485, t=179 and

    J=[7,42) union [51,93) union [135,179).

For its complete native word, D=2^485-3^306 and

    R_J=62413388363063844498140733275992857756435693973617735229508408439775138593526358361993940475776036875572965123442181117999973885359993461347429350566711.

Exact arithmetic gives floor(R_J/D)=611504023, while D does not divide
R_J. All 306 cyclic numerators are distinct, C_0=min C_i>2D,
max C_i<3C_0+D, and gcd(D,C_i)=1. The literal word uses only 1,2,3.
The retained `norm_escape.json` and checker rebuild every numerator.
Thus a uniform |R_J|<D for all three-interval band profiles is false.
The witness is rational with denominator D; it does not refute an
ordinary-source-only theorem or the actual norm divisibility filter.

## Verification and scope

The shared evidence checks all 35042 band subsets in the declared
36 cells, all 53 positive coprime words over {1,2,3} of lengths 2--4
for the general boundary formula, and the exact long size witness.
It also reconstructs both mandatory 306-phase profiles with their
original gcds 1 and 929 and the native controls. These are finite
checks of an author proof, not independent verification.

Positive 3x+1 enters the band representation and D>0. Integrality
enters precisely at g=D. For rational profiles only g divides the norm.
The native controls with actual multiplier and offset satisfy the
corresponding necessary full-numerator identities. The norm argument
does not give a universal all-height or noncoprime consumer.
