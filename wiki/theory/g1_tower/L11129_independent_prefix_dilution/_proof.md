---
name: theory/g1_tower/L11129_independent_prefix_dilution/_proof
title: Dilution of a fixed circuit by independent prefix phases — argument
desc: In the complete independent-prefix model, the free insertion costs5/K while the source97 circuit credit is asymptotic to minus27/K squared.
tags: []
sources: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T06:39:14Z
---

# Dilution of a fixed circuit by independent prefix phases — argument

Define the angular function

    J0(t)=integral_(theta) exp(i t cos theta)

and the positive kernel

    K(t)=(t/4) integral_(u>0) exp(-u-t^2/(4u)) du/u^2.

The numerical code calls this kernel scipy.special.k1. Its properties used here are derived directly. Direct calculation gives

    log(1+r^2)=2 integral_(t>0) K(t)[1-J0(tr)] dt,          (P1)
    0<t K(t)<=1,   t K(t)->1 as t->0.                    (P2)

For P1, use the two-dimensional Gaussian Fourier integral
integral t exp(-t^2/(4u))J0(tr) dt=2u exp(-u r^2), substitute the displayed
positive integral for K, and then integrate
exp(-u)(1-exp(-u r^2))/u. The factor 1-J0 is nonnegative. For P2, the
substitution v=t^2/(4u) gives

    t K(t)=integral_(v>0) exp(-v-t^2/(4v)) dv.

For independent uniform circle variables U_i, rotational averaging gives

    E J0(t|C+sum_i a_i U_i|)
        = E J0(t|C|) product_i J0(t|a_i|).                (P3)

This follows by inserting the angular average in J0 and taking each U_i
expectation first. It integrates independent phases without deleting their
contribution to the logarithmic weight. It is not an independence assertion
about heads whose actual character vectors are dependent.

### The original source97 circuit after an actual prefix

For each separately fixed integer n_K=97*2^K, the first K steps are even
and reach97. Divide the entire residual by the unit monomial at that head;
this changes no boundary norm. Put

    gamma=1-w, A=1-w^2, B=1-w^4, D=w(1-w^5).

When the prefix phases and the old circuit coordinates are independent,
the full old residual through cut K+9 has exactly the law

    R_old=gamma sum_(i=1)^(K+1) U_i + A(1+a)+B z,

where all displayed circle variables are independent, conditional on w.
The extra one among the K+1 variables is the old source97 head at time8.
The actual new residual adds D z^2. The free comparison adds D e, with e
independent. Neither comparison removes a prefix block or a terminal term.

The rank hypothesis was checked over Q for
K=0,1,2,3,4,8,12,16,20,24. The columns are w, the three nonconstant old
source97 heads, and the K characters

    s^(-ell) chi((97*2^ell+1)/98), 1<=ell<=K.

Their ranks are exactly K+4. Full rational rank of these integer characters
makes their joint distribution product Haar, even if the lattice is not
primitive. Thus P3 is the actual same-source Haar calculation at each
listed n_K. No independence at untested K is assumed, and no changing
source family is used as an infinite H1 source.

Let B_K denote the free complete mass increment, and S_K the actual mass
minus the free mass at the new cut. P1-P3 give exact one-radial-variable
representations, with w and z averaging only in the small core. For example

    Phi_old=J0(t|A|)^2 J0(t|B|) J0(t|gamma|)^(K+1),
    B_K=2 integral K(t) Phi_old [1-J0(t|D|)] dt dw.

For S_K replace the last bracketed free core by its difference from
E_z J0(t|A+Bz+Dz^2|), retaining the common factors
J0(t|A|)J0(t|gamma|)^(K+1). This is an exact full-old-weight formula.

Exploratory numerical values (not interval certificates) are:

| K | source | free baseline | signed credit | complete increment |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 97 | .1720449713 | -.0227320710 | .1493129003 |
| 4 | 1552 | .1276041604 | -.0180206149 | .1095835455 |
| 8 | 24832 | .1062321655 | -.0138471528 | .0923850127 |
| 16 | 6356992 | .0832134853 | -.0089402595 | .0742732258 |
| 24 | 1627389952 | .0697425021 | -.0063068945 | .0634356076 |

The two numerical grids agree at these cuts to less than 4e-11. That is a
convergence diagnostic, not a rigorous error bound. At K=0 the result also
lies within L11126's previously certified intervals. The exact formula and
rank calculation do not depend on trusting these decimals.

## Fixed-circuit credit behind a large independent prefix

There is a proved statement about the full-weight model in P1:

    K B_K -> 5,
    K^2 S_K -> -27,                                      (P4)
    M_new-M_old = 5/K+o(1/K).

It applies to the independent-prefix model for all K, and to actual sources
at every K where the stated rank hypothesis holds. It is not a theorem
that the actual rank hypothesis holds for infinitely many K.

Here is a self-contained justification. Write every small core coefficient
as gamma times a bounded polynomial in w: A/gamma=D_2(w), B/gamma=D_4(w),
D/gamma=wD_5(w), where D_b=1+...+w^(b-1). All core random variables after
division by gamma have uniformly bounded modulus. For two such cores
C_0,C_1, independent of the K+1 noise phases, P1-P3 express the mass
difference using J0(rho)^(K+1), with rho=t|gamma|.

The needed integral localization is elementary. For 0<=rho<=1,

    0<J0(rho)<=exp(-rho^2/8).

This follows by averaging the fourth-order cosine upper bound and the
second-order lower bound. On each compact interval avoiding zero,
|J0| has supremum less than one: equality in the triangle inequality would
make exp(i rho cos theta) constant. Splitting its defining oscillatory
integral within epsilon of each stationary endpoint and integrating the
middle by parts gives |J0(rho)|<=3/sqrt(rho) for rho>=1, using
epsilon=rho^(-1/2). Therefore, for each positive integer q,

    integral min(rho^(2q),1)|J0(rho)|^K d rho/rho = O(K^(-q)). (P5)

For example, split at1 and36; the middle interval decays geometrically,
and the final interval is bounded by 2*2^(-K)/K. The small interval is
bounded by a Gaussian integral. These facts also justify dominated
convergence after rho=y/sqrt(K); P2 provides the remaining kernel bound.

If the normalized second moments differ by Delta_2, the Taylor expansion
of J0 at zero gives K times the mass difference tending to Delta_2. If
those moments agree and the fourth moments differ by Delta_4, K^2 times
the difference tends to -Delta_4/4. In detail, the relevant small-rho
terms in the difference of angular characteristic functions are
rho^2 Delta_2/4 and -rho^4 Delta_4/64, respectively. The integrals of
y exp(-y^2/4) and y^3 exp(-y^2/4) are2 and8. The uniform core bound and
P5 dominate the remainders, also after w integration. The point w=1 is
irrelevant to Haar integration; the normalized coefficients extend there.

For the baseline, Delta_2=|D_5(w)|^2, of circle mean5. For the actual
circuit against its free comparison the second moments agree, and

    Delta_4=4 Re[w D_2(w)D_5(w) conjugate(D_4(w))^2].

This is a direct expansion: the only extra fourth-moment collision is
between the constant/quadratic product and the two linear terms. The
constant coefficient of wD_2D_5 conjugate(D_4)^2 is

    2+6+8+6+4+1=27.

This proves P4, including its sign. In particular the circuit's fraction
of the free insertion cost tends to zero like 27/(5K). A fixed local
negative credit is not transported with constant effectiveness through a
large independent old prefix.

Scope: P4 rejects that uniform local-payment mechanism. It does not prove
an obstruction to multiple coupled circuits, to a growing core, to an
actual H1 orbit or to its allowance C(n). Repeatedly applying P4 after
inserting dependent circuits would require a new independence argument.
No such iteration is made.

The finite native rank tests use relative characters at the original source. The model asymptotic does not assert that those ranks hold for infinitely many native prefixes, or that the moving sources form one H1 orbit.
