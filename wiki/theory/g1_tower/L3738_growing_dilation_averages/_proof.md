---
name: theory/g1_tower/L3738_growing_dilation_averages/_proof
title: Integer dilation averaging and the remaining mass increment
desc: Complete geometric products preserve normalization, Fourier correlations pay their finite-cut overhead, and a long frequency chain defeats uniform binary coercivity without refuting a source-dependent H1 estimate.
tags: []
sources: []
created: 2026-10-28T04:00:27Z
updated: 2026-10-28T04:00:27Z
---

# Integer dilation averaging and the remaining mass increment

All measures are normalized Haar. Retain the factors, notation and
normalization of
[[theory/g1_tower/L3737_relative_return_transport/_proof|L3737's complete-return construction]].
In particular A_(N,d)(0,u)>0 and |A_(N,d)|^2=W_(N,d), and any normalized
time-Hardy correction has complete energy at least exp(M_N).

## The full update at arbitrary width

Suppose h is time outer, has positive time-zero value, bounded boundary
modulus and inverse, and integral log h(0,u)=0. At a later complete cut M
and current scale D put Z=|h|^2 W_(M,D). For K>=1 define

    d_j=2^(K-j)a^j, 0<=j<=K,
    P_K f=(1/(K+1))sum_(j=0)^K f(s,u^d_j),
    C_j=h(s,u^d_j) A_(M,Dd_j),
    g_K=(product_(j=0)^K C_j)^(1/(K+1))/A_(M,2^K D).       (1)

All roots are analytic in time and positive at zero. The zero-free
factors and strict bounds justify each root and quotient. Covering
invariance in u gives integral log g_K(0,u)=0. Its complete new energy
density is exp(P_K log Z), with every numerator and terminal row retained.
Pointwise arithmetic-geometric mean followed by integration gives

    integral exp(P_K log Z)<=integral Z.

Write w_K(s)=integral_u exp(P_K log Z). If |B_K|^2=w_K is the
canonical time outer factor, multiplication by B_K(0)/B_K costs no
time-zero normalization and gives

    e_K=exp(integral_s log w_K).                          (2)

This is the same paid time correction as in L3737. Its time-only
restart remains available with the complete periodic bounds there.
For the direct cut-N construction take h=1, M=N and D=1.

## Correlation identity and fixed-cut convergence

Set f=log Z-integral_u log Z and suppose |f|<=B. Define

    C_l=integral f(s,u^(2^l)) f(s,u^(a^l)).

Expanding the square of P_K f, divide each pair's two dilations by
their common integer factor. The remaining pair is 2^l,a^l where
l is the difference of their indices. There are K+1-l such pairs.
Thus exactly

    ||P_K f||_2^2=[(K+1)||f||_2^2
                 +2 sum_(l=1)^K (K+1-l) C_l]/(K+1)^2.    (3)

These are correlations of the actual complete forced log weight.
For each s, P_K f has spatial mean zero and absolute value at most B.
The inequality e^x<=1+x+(e^B/2)x^2 on [-B,B] and log(1+x)<=x give

    0<=log e_K-M_M
      =integral_s log integral_u exp(P_K f)
      <=(e^B/2)||P_K f||_2^2.                            (4)

Here integral log Z=M_M, because h is normalized and time outer.

If f has no zero spatial frequency and its spatial Fourier support
is in [-R,R], then C_l=0 whenever a^l>R. Indeed a matching pair
requires m 2^l=n a^l, with nonzero integers m,n of absolute value
at most R. Since a is odd, a^l divides m. The remaining correlations
have absolute value at most ||f||_2^2. Hence (3) tends to zero for each
such polynomial. Finite spatial Fourier approximation, allowing L2
time-dependent coefficients, and the L2 contraction of P_K extend this
conclusion to every L2 f of zero spatial mean. Formula (4) therefore
proves e_K tends to exp(M_M) at each fixed full return. There is no
uniform-in-M assertion in this convergence proof.

## An explicit finite width with a paid Fourier tail

For the direct graph put U=N^2+1 and Delta=max x_t-min x_t. If
Delta=0, log W_N is spatially constant; its time correction attains
exp(M_N) already. Otherwise choose an integer m>=1 and set

    eta=1/[16m(N+1)], J=8m(N+1)(N^2+2), R=J Delta,
    B0=bitlength(U), b=bitlength(R),
    K=64m^2(N+1)^2(1+2b)(B0+1)^2.                       (5)

The bitlength of a positive integer is floor(log2 x)+1. Every quantity
in (5) is an explicit integer or rational determined by this prefix.
The bound 1<=W_N<=U gives, for C=(N^2+2)/2 and v=1-W_N/C,

    |v|<=N^2/(N^2+2)<1.

The finite Laurent polynomial L_J=log C-sum_(j=1)^J v^j/j approximates
log W_N with uniform error at most

    (N^2+2)/[2(J+1)]<=eta.                              (6)

This follows from the absolutely convergent logarithm series, bounding
its geometric tail by 1/((J+1)(1-|v|)). The polynomial has spatial
degree at most J Delta=R. After spatial centering, g=L_J-integral_u L_J
has no constant frequency, ||g||_2<=B0+1, and
||f-g||_2<=2eta, where f=log W_N-integral_u log W_N.

At most b positive correlations in (3) can remain for g. By (5),

    ||P_K g||_2^2<=(1+2b)(B0+1)^2/(K+1)<=4eta^2,
    ||P_K f||_2<=4eta.

Since |f|<=log U, equation (4) gives

    0<=log e_K-M_N<=8U eta^2<=1/(32m^2).                 (7)

The width can be impractically large; no efficient implementation is
asserted. Its role is a fully paid finite construction. The factors in
(1)-(2) do not require M_N as a normalizing constant. Choosing m to grow
across cuts makes the overhead in (7) summably small, but supplies no
upper bound for M_N. The spatial degree enters only this finite Fourier
tail estimate, not a separate orbit-height hypothesis.

## Exact cumulative decomposition

Let f_N=log W_(N,1) and f_N^c=f_N-integral_u f_N. Apply (1)-(2)
at successive cuts N_i with widths K_i and scales
D_(i+1)=2^(K_i)D_i. For the final correction at cut i write

    y_i=log(|h_i|^2 W_(N_i,D_i)), R_i=y_i-integral_u y_i,
    chi_i=integral_s log integral_u exp(R_i).

After the time correction, integral_u exp(y_i)=e_i at every s.
The integrated logarithmic normalization implies integral y_i=M_(N_i).
Solving for the spatial constant of y_i and integrating proves

    log e_i=M_(N_i)+chi_i, chi_i>=0.                     (8)

Let U_d f=f(s,u^d). Centering the full forced weight before the next
time correction gives exactly

    R_(i+1)=P_(K_i)[R_i+U_(D_i)(f_(N_(i+1))^c-f_(N_i)^c)]. (9)

The time-only correction disappears from (9), but all earlier centered
increments are propagated. For an initial exact optimizer R_0=0.
A time-only restart replaces R_(i+1) by U_(D_(i+1)) f_(N_(i+1))^c;
equation (8) still holds, and propagation starts anew.

In particular, for mu_i=M_(N_(i+1))-M_(N_i),

    log e_I-log e_0=sum_(i<I)mu_i+chi_I-chi_0.            (10)

The spatial and temporal savings are already included in chi. They
are not additional negative terms that can be subtracted again from
sum mu_i. Bounding that signed sum on a cofinal sequence of one H1
source is the remaining mathematical input.

## A fixed-source failure of uniform binary coercivity

Let beta=(3-sqrt(5))/2, lambda=1/beta, tau=1/10, and

    v_L(u)=(1/L)sum_(j=0)^(L-1) Re u^(2^(L-1-j)3^j), L>=1.

All frequencies are distinct positive integers. Orthogonality and the
two unmatched endpoints after dilation give

    integral v_L=0, |v_L|<=1, ||v_L||_2^2=1/(2L),
    ||v_L(u^2)-v_L(u^3)||_2^2=1/L^2.                     (11)

Use the ordinary source 1, with the complete odd/even return from cut
1 to cut 2: W_1=2 and W_2=3+s u+(s u)^(-1). The old correction

    h_L=exp(tau v_L/2)/(1+beta s u)

is time outer, bounded with bounded inverse, and has positive time-zero
row of logarithmic mean zero. Its complete new weight is
Z_L=lambda exp(tau v_L). Put z_L=integral Z_L. Integrating the old
metric in time gives the exact full forcing

    Delta=lambda(1-2/sqrt(5))integral exp(tau v_L)>0.       (12)

Taylor's theorem and (11) imply

    z_L-lambda>=lambda exp(-tau) tau^2/(4L),
    S_L<=(lambda exp(tau) tau^2)/(8L^2),
    S_L/(z_L-lambda)<=exp(2tau)/(2L)<5/(8L).              (13)

For the upper bound use the Lipschitz constant (tau/2)exp(tau/2)
of exp(tau x/2) on [-1,1] in the full square-root saving.
For the lower bound use the second derivative floor exp(-tau) in
the exponential expansion and integral v_L=0.

The new mixed energy density is independent of s, so its time saving
is zero. Moreover z_L<=lambda exp(tau)<(21/8)(10/9)<3. The time-only
restart at cut 2 costs exactly three, hence also gives no saving.
There can therefore be no positive uniform fraction of z_L-exp(M_2)
removed by binary mixing, time correction and restart. Equations
(12)-(13) likewise exclude a positive uniform fraction of the full
forcing. This concerns arbitrary admissible current corrections;
it does not assert that the chosen update history produces h_L, or
that this periodic source satisfies H1. L is a correction-frequency
parameter, not a claimed depth of this source.

## The growing-width repair passes this counterexample

Take a=3. In P_K v_L the Fourier coefficients are the convolution of
two constant sequences of lengths L and K+1. If K+1>=L, summing the
two triangular ends and the constant middle gives

    ||P_K v_L||_2^2/||v_L||_2^2
      =L/(K+1)-(L^2-1)/(3(K+1)^2)<=L/(K+1).              (14)

For K=1 the ratio is 1-1/(2L). Taylor's theorem, now using the upper
second derivative exp(tau), yields

    [integral lambda exp(tau P_K v_L)-lambda]/[z_L-lambda]
      <=exp(2tau)L/(K+1).

Thus K=5L-1 reduces this excess by at least a factor of four, with
the complete metric and normalization included. The repair does not
remove the positive intrinsic return cost in (12), and proves no
cumulative H1 estimate.
