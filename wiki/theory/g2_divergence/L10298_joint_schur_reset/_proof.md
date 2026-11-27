---
name: theory/g2_divergence/L10298_joint_schur_reset/_proof
title: "Joint endpoint Schur reset with scalar-compatible finite covers: argument"
desc: "Finite time Schur elimination retains both mixed evaluations, the complete changing weight and the original head; cyclic covers preserve scalar compatibility."
tags: []
sources: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:53:06Z
---

# Joint endpoint Schur reset with scalar-compatible finite covers: argument

***

Here T_(a,c)(x)=x/2 for even x and (ax+c)/2 for odd x. All window
lengths N and cover sizes m are positive integers, and p>=0 is an integer
prediction order. All integrals are normalized Haar integrals. Let s be the time variable and
u the spatial variable. Write F_N=sum_(t<N)s^t u^(x_t), D_N=sum_(t<N)s^t,
b_N=1+|F_N|^2+|D_N|^2 and W_N=integral log b_N. A Fourier variable is not
an orbit state. Every integer exponent and head comes from the same n.

## Joint lift and the two mixed evaluations

The even and odd branches give immediately

    sigma(x)|(u^2,u^2,u)=u^x,
    sigma(x)|(u,u^a,u^((a+c)/2))=u^(T_(a,c)x).

For a pair (x,y), the character sigma(y)conj(sigma(x)) is respectively

    v^((y-x)/2),                         x,y even;
    w^((y-x)/2),                         x,y odd;
    phi w^((y-1)/2) v^(-x/2),           x even, y odd;
    phi^(-1) v^(y/2) w^(-(x-1)/2),      x odd, y even.

Both mixed terms retain the absolute endpoints. Their restrictions agree
with the two-endpoint reset of
[[theory/g2_divergence/L10294_joint_endpoint_reset_kernel/_index|L10294]].
For source 19, lag 3, the pairs (19,22) and (17,20) have lift exponent
triples (11,-9,-1) and (10,-8,-1). Their old displacements are both 3;
their native ternary displacements are -18 and -16. The head is (19,22).
Neither mixed term can be reconstructed from displacement and parity alone.

## Pointwise time elimination

For theta=(v,w,phi), put F_N^J=sum_(t<N)s^t sigma(x_t). The positive
symbol beta_N=1+|F_N^J|^2+|D_N|^2 has coefficients

    c_0=2N+1,
    c_l=(N-l)+sum_(t<N-l)sigma(x_(t+l))conj(sigma(x_t)), 0<l<N,
    c_l=0 for l>=N, c_(-l)=conj(c_l).

Its Gram matrix G_(N,p)=(c_(i-j))_(0<=i,j<=p) is at least I. If D is
the block deleting index 0 and r the remaining first column, completing
the square gives the unique normalized minimizer h=(1,-D^(-1)r) and

    epsilon_(N,p)=c_0-r*D^(-1)r=det G_(N,p)/det G_(N,p-1).

The empty determinant is 1. Every inverse exists at every theta; therefore
these pointwise equalities can be restricted to either curve. This does
not commute spatial integration with a change of measure or quotient.

Write F'=F_N(Tn). The unchanged source gives

    F_(N+1)(n)=u^n+sF', D_(N+1)=1+sD_N,
    b_(N+1)(n)=b_N(Tn)+q_N,
    q_N=2+2Re[s(u^(-n)F'+D_N)].                        (1)

Consequently the time head matrix Q has q_0=2 and
q_l=1+u^(x_l-n) for 1<=l<=N, and q_l=0 afterwards. Put G'=G_shift.
For its normalized minimizer h, set r_new=(G_new h)_rest. The new
minimizer is h-(0,D_new^(-1)r_new). Expansion gives

    epsilon_new=epsilon_shift+h*Qh-r_new*D_new^(-1)r_new. (2)

The last term is nonnegative. Crucially it uses the inverse for the
complete NEW density, not a flat or old inverse. Equivalently, with
A_p=G'_p^(-1/2)Q_pG'_p^(-1/2),

    log(epsilon_new/epsilon_shift)
      =tr log(I+A_p)-tr log(I+A_(p-1)).                (3)

Both nested matrices have their own complete inverse. A_p may be
indefinite; I+A_p is positive. Formula (3) retains the entire determinant.

For fixed theta, the time outer function of beta_N has squared constant
coefficient exp(integral_s log beta_N). Its reciprocal, normalized at
zero, is analytic and bounded because beta_N>=1. Taylor approximation in
the beta_N norm therefore gives

    epsilon_(N,p) decreases to exp(integral_s log beta_N).

One can alternatively use the time part of
[[theory/g2_divergence/L10292_lexicographic_density_optimizer/_index|L10292's outer-function argument]].
The bounds 1<=epsilon<=2N+1 permit bounded convergence in theta, for each
FIXED N. They give no interchange of a growing window with a fixed order.
Thus, defining

    Delta_N=W_N(Tn)-W_N(n),
    eta_N=W_(N+1)(n)-W_N(Tn),

one has exactly W_(N+1)(n)-W_N(n)=Delta_N+eta_N. Finite implementations
may retain the rational refits of
[[theory/g2_divergence/L10293_finite_signed_refund_charges/_index|L10293]],
with logarithmic errors delta_j=2^(-j-2) and total at most 1/2.

## Scalar compatibility on a finite cover

For |u|=1 define C=C_m(u) by C e_r=e_(r+1) for r<m-1 and
C e_(m-1)=u e_0. It is unitary, C^m=uI, and has simple spectrum consisting
of the roots t^m=u. First form the joint lift with commuting unitaries
V,W,Phi, replacing each monomial by the corresponding matrix. Its
positive block time Gram and Schur complement exist before restriction.
Restrict to (C^2,C^2,C) or (C,C^a,C^((a+c)/2)). These give the original
and native successor matrix series, with every mixed term and C^n intact.

All restricted Gram blocks commute with C. Inversion of the full block
matrix and uniqueness of the normalized minimizer imply that every
optimizer block commutes with C. Since C has simple spectrum, that
commutant consists of linear combinations of I,C,...,C^(m-1). Thus the
blocks describe one scalar function on the cover t^m=u, without forcing
incompatible coefficients onto one scalar series.

Diagonalize C. Each eigenspace has precisely the scalar time Gram at t,
so, for its block Schur complement E,

    det E_(m,N,p)(u)=product_(t^m=u)epsilon_(N,p)(t),
    (1/m) integral_u log det E_(m,N,p)=integral_t log epsilon_(N,p). (4)

The Haar covering identity requires no global root branch. For each fixed
N the p limit of (4) is W_N. No extra gain is supplied by m: division by
m is required. If H is the normalized shifted matrix optimizer and
R=(G_new H)_rest, the matrix version of (2) is

    E_new=E_shift+H*QH-R*D_new^(-1)R,                  (5)
    Q_0=2I, Q_l=I+C^(x_l-n), 1<=l<=N.

## Controls and scope

The source-1 filter 1-s^2 has complete lifted energy at most 10, for every
spatial point and N. The analogous positive 3x-1 period-three cycle from 5
is paid by 1-s^3 with energy at most 14. At source 27, the M=32 row
s^7(u^87-u^119) remains, and on a four-fold cover its spatial factor is
v^21 C_4(v)^3(1-v^8). It is nonzero at v=(3+4i)/5; evaluating only where
v^8=1 would hide it. Sources 37 and 10075 retain their opposite diagonal
norm changes, 17 to 21 and 32 to 30. No monotonicity is imposed.

The evidence checks (2) exactly at u=i, p=3, and (4)-(5) with m=4,p=2,
including original heads on sources 61570880603/42, 106603/24 and
924287004271/44, both controls and the source-27 cuts 4 and 6. These are
finite algebra tests, not Haar bounds. The arbitrary native a,c formulas
show that positivity alone cannot supply a ternary exclusion. The open
input is a source-dependent bound for the cumulative COUPLED determinant
on original H2 cuts, as stated by
[[theory/g2_divergence/L10296_original_shallow_prediction_gain/_index|L10296]].
