---
name: theory/g2_divergence/L10304_proper_schur_factors_miss_full_mass/_proof
title: "Bounded proper Schur factors with unbounded complete mass: argument"
desc: "An explicit positive rational polynomial family keeps every proper coordinate Schur factor bounded before and after time elimination while its full Haar determinant grows."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Bounded proper Schur factors with unbounded complete mass: argument

***

Let C=C_4(u) be the cyclic unitary with C e_j=e_(j+1) for j<3
and C e_3=u e_0, |u|=1. Its eigenvalues are t^4=u and its normalized
eigenvectors have every coordinate of modulus 1/2. All circle integrals
are normalized Haar integrals. The time Schur matrix E_(L,p) is obtained
by minimizing the Gram of the symbol B_L over matrix polynomials of time
degree at most p whose constant coefficient is I. Diagonalizing C splits
the quadratic form into scalar spatial channels. Off-diagonal channel
coefficients have zero prescribed constant term and attain their minimum
at zero; each diagonal channel gives the scalar time error epsilon_p(t).
Consequently E_(L,p) is diagonal in this same eigenbasis.

The following construction is a generic positive polynomial symbol with
a fixed head, not the endpoints of one native integer orbit. Its
coefficients are positive rational numbers; the time-one coefficient is
a packet of spatial monomials. This scope is essential.

Fix n=19, c=15/8, m=4 and L>=1. Put

    P_L(t)=t((1+t)/c)^L,
    F_L(s,t)=t^n+s P_L(t), D(s)=1+s,
    b_L=1+|F_L|^2+|D|^2,
    B_L=I+F_L(s,C)^*F_L(s,C)+|D|^2 I.

Every exponent is a positive ordinary integer. The head and its derivative
are not deleted or averaged. The exact complete head update holds relative
to the shifted packet P_L and D_shift=1:

    B_L=(2I+P_L(C)^*P_L(C))+Q,
    Q=2I+s(C^(-n)P_L(C)+I)+its adjoint term.

This is the algebraic head identity only; no native curve/reset relation
between these packets as L varies is asserted.

The set |1+t|>15/8 on the unit circle is an arc of length LESS than pi/2:
it is cos(theta)>97/128, and 97/128>1/sqrt(2). Therefore at most one of
the four roots t^4=u has |P_L(t)|>1. At every other root |F_L|<=2 and
|D|<=2, so b_L<=9. If v is the normalized cyclic eigenvector of the one
possibly large mode, then

    B_L^(-1) >= (I-vv^*)/9.

If there is no large mode, choose any cyclic eigenvector. Every coordinate
of v has squared modulus 1/4. For any proper coordinate set A, k=|A|<=3,
define S_(A,L)=[(B_L^(-1))_(A,A)]^(-1). Then

    (B_L^(-1))_(A,A) >= (1-k/4) I_k / 9,
    S_(A,L) <= [9/(1-k/4)] I_k <= 36 I_k.              (P5)

Thus ALL proper coordinate Schur factors, even if A is selected using the
original head, any finite source list or the observed density, have
uniformly bounded log determinants. Their Haar means are bounded too.
Block elimination retains the exact factorization
det B_L=det B_(A^c,A^c) det S_(A,L), with the complete complementary block.

Nevertheless their complete normalized determinant has unbounded mean.
On |arg t|<=pi/6, a set of measure 1/6,

    |1+t|>=sqrt(2+sqrt(3))>19/10,
    |P_L(t)| >= (76/75)^L.

For every s, writing R=|P_L|>=1, |F_L|>=R-1 and
1+(R-1)^2>=R^2/2. Positivity of log b_L elsewhere gives

    integral_(s,t) log b_L
       >= (L/3) log(76/75) - (log2)/6 -> infinity.     (P6)

Diagonalization gives det B_L=product_(t^4=u)b_L(s,t). The map t -> t^4
preserves normalized Haar measure, so averaging over the four roots makes
this exactly (1/4) integral log det B_L.
The entire growth remains in the complementary determinants. This is an
analytic Haar counterexample, with the full inverse weight, to the
proposed inference that paying every proper coordinate Schur factor pays
the complete determinant. Averaging those factors or taking the best
proper set cannot repair that inference.

This countertest also survives TIME elimination before coordinate pinning,
so it is not an artifact of using the raw density instead of its time
Schur matrix. The scalar time symbol has only

    c_0(t)=4+|P_L(t)|^2,
    c_1(t)=1+t^(-n)P_L(t), c_(-1)=conj(c_1).

For every time order p its normalized minimum epsilon_p(t) is at most
c_0(t), and is at least exp(integral_s log b_L(s,t)), by Jensen applied
to b_L|h|^2 and to the normalized analytic polynomial h. Thus epsilon_p
is at most 5 at every low mode. On the smaller arc used in (P6) it is at
least |P_L|^2/2. The compatible matrix E_(L,p) consequently obeys the
same proper-coordinate bound with 5 in place of 9, at EVERY order p:

    [(E_(L,p)^(-1))_(A,A)]^(-1) <= [5/(1-k/4)] I_k <= 20 I_k.

Its full normalized log determinant still satisfies the divergent lower
bound (P6), uniformly in p. Passing to growing or infinite time order
does not close this generic missing-complement inference. This statement
does not rule out a native arithmetic bound for a growing-order bank.

The finite exact first test checks every proper subset for L=1,4,16,
42 subsets in total, at s=i,u=1. It checks (P5) by all principal minors,
the complete determinant factorization, and the retained head identity.
It also checks 126 proper subsets after exact time elimination at orders
0,1,2, using the tridiagonal Schur recursion
E_0=c_0, E_p=c_0-c_1^* E_(p-1)^(-1)c_1. The high eigenvalue and every
complete complementary determinant are retained.
The argument above proves the uniform Haar statements independently of
those point tests.

The proper-coordinate bounds hold uniformly in L, in all spatial and
time variables where applicable, and in every time prediction order.
The divergent lower bound therefore survives growing time order and
spatial Haar integration. The counterexample does not assert the absence
of a source-dependent native estimate using the complete determinant.
