---
name: theory/g2_divergence/L4334_cofinal_full_rank_exit_banks/_proof
title: Cofinal full-rank exit banks under divergence — proof
desc: |
  Exact hypotheses, integer argument and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Cofinal full-rank exit banks under divergence — proof

***

## Exit notation and nonzero triple failures

This proof uses DIV, actual
positive prefix arithmetic and L4333's identities. It does not require
L683, a positive rate, bounded return gaps or a finite real prefix limit.

At an exit T immediately following an even branch put

    y=z_T, a=3^O_T, b=E_T-2^T,
    n=az+b=2^T(y-1)=2^u q,
    k=u-T>=1, q odd positive,
    c=-n-b y.

The two original prefix coefficients of the square are n+b-c and c.
They are retained throughout. For a bank, write W_ij=a_i n_j-a_j n_i.
Exit valuations increase strictly, and v2(W_ij)=u_i for i<j.
The constant d=v2(z) satisfies v2(b_i)=v2(c_i)=d and u_i>d.

### A bounded coordinate and an escaping coordinate

For successive exits, let h>=1 be the intervening even-run length.
Exact prefix transport gives

    a'=3^h a,
    b'=3^h b+2^u(3^h-2^h).

Consequently b/a strictly increases and

    r_i=a_i/n_i=1/(z+b_i/a_i)

strictly decreases through positive numbers. These conclusions also
hold on any subsequence of exits.

Eventually b_i/a_i is positive on a divergent orbit. Indeed C_t=E_t/a_t
is nondecreasing and is bounded below by a positive constant after the
first zero branch. If b_i/a_i<=0 at arbitrarily late exits, then

    0<C_T=b_i/a_i+2^T/a_i <= 2^T/a_i
         =(z+b_i/a_i)/(y_i-1)<=z/(y_i-1) -> 0,

contradiction. This uses y_i->infinity, not convergence of C_t.
After a fixed sufficiently late exit, b_i/n_i is therefore bounded
below by some epsilon>0.

Fix a zero length k occurring at infinitely many selected exits. Define

    g_i=(c_i/n_i)(2+1/q_i).

Since c_i/n_i=-1-(b_i/n_i)y_i, we have

    g_i < -2 epsilon y_i -> -infinity.

Thus the r_i are bounded and distinct, while the g_i escape to minus
infinity. The points (r_i,g_i) cannot lie on one affine line in any tail.

This is a constructive noncollinearity test. Given two late points,
let ell(r) be their affine interpolant, and let

    epsilon=b_1/n_1>0,
    M=max(0,-ell(0),-g_1).

For every later same-k exit, 0<r_i<r_1 and ell(r_i)>=-M. The sufficient
condition 2 epsilon y_i>M implies g_i<ell(r_i). DIV forces such an
exit. It gives no useful bound on its original coefficient price.

### Exact equivalence with a nonzero first failure

For three exits let

    p=(n_1 n_2 W_12,-n_0 n_2 W_02,n_0 n_1 W_01),
    H=gcd(p), w=p/H, N=n_0 n_1 n_2.

L4333 gives a genuine initial row (-Az,Az^2), with A odd nonzero,
and zero evaluations at shifts j<k. When all three zero lengths are k,

    F_k(z)=(N^2/H)*[
        (r_1-r_2)g_0+(r_2-r_0)g_1+(r_0-r_1)g_2].       (1)

This follows from w_i*n_i^2=(N^2/H)*(r_j-r_l), with cyclic signs.
The rational factor N^2/H is left as written; no unjustified division
in the integer coefficient dictionary is performed. Equation (1)
is nonzero exactly for noncollinear points. Therefore there are cofinal
nonzero first failures in every infinite constant-k subsequence.

For any cofinal exit collection, either its zero lengths are unbounded,
in which case one chosen exit and two later larger lengths have a
unique minimum, or they are bounded, in which case some k occurs
infinitely often and (1) applies. L4333 covers the unique-minimum case.
This proves cofinal first-failure occurrence in either case.

There is also a small valuation improvement to the old case split:
when the minimizing set is {0,1} or {0,2}, its two correction summands
have different dyadic valuations. The first failure is nonzero with
primitive precision u_2. Only a minimizing set containing both 1 and 2
can have lowest-order cancellation. The positive cycle remains an
all-zero control; it has bounded y and g, so it fails the new hypothesis.

## Rank-two banks and their full image index

The output rank is part of the conclusion, rather than an assumption of the lattice calculation.

For four selected exits let K be the saturated integer kernel of

    C = [ (n_i^2)_i ; (a_i n_i)_i ].

The two rows are independent because the r_i are distinct. Thus K has
rank two. For w in K put A(w)=sum w_i a_i^2 and k=min k_i. The same
raw two-prefix weights satisfy

    F_j(w)=(-z A(w),z^2 A(w))                  for 0<=j<k,
    F_k(w)=(-z A(w),z^2 A(w))
           +sum_(k_i=k) w_i c_i(2a_i,2b_i+2^u_i).       (2)

This follows from the same two zero moments as L4333, for every w in
the full kernel, not just a cleared rational basis. The price is

    sum_i rho_i |w_i|,
    rho_i=|n_i+b_i-c_i|+|c_i|.                         (3)

### Unbounded zero lengths

Choose four exits with a unique smallest zero length, at index i.
The two output directions in (2) are (-z,z^2) and
(2a_i,2b_i+2^u_i); their determinant is

    -z*(2n_i+2^u_i) != 0.

The functionals A(w) and w_i are independent on K over Q. Otherwise
a relation A-lambda*w_i in the row span of C would give

    r_j^2=alpha+beta*r_j

at the three other distinct r_j, impossible for a monic quadratic.
Also w_i is not identically zero, since the other three columns of C
still have rank two. Thus the output of K has rank two.

Unbounded zero lengths let this selection be made after any cutoff:
choose one exit, then three later exits of larger zero length.

### Bounded zero lengths: real escape followed by dyadic separation

Pass to an infinite constant-k subsequence. In addition to r_i,g_i define

    f_i=-z*r_i^2+2*r_i*c_i/n_i.

Normalize the coefficient weights by mu_i=w_i*n_i^2. The two constraints
become sum mu_i=sum mu_i*r_i=0. Modulo these constraints, the leading
coordinate and the evaluation of (2) are respectively

    sum mu_i*f_i,    sum mu_i*g_i.                    (4)

Indeed the leading coordinate is -z*sum w_i*a_i^2+2*sum w_i*a_i*c_i, and the evaluation is sum w_i*c_i*2^u_i*(2q_i+1); dividing each summand by n_i^2 gives (4) exactly.

The triple argument gives three points for which (1,r_i,g_i) are independent.
Let the unique rational coefficients interpolating their f_i be

    f_i=lambda*g_i+mu*r_i+nu.

At every exit the exact valuations are

    v2(r_i)=-u_i,
    v2(g_i)=d-u_i,
    v2(f_i)=d-2u_i.                                (5)

For g_i, use v2(c_i)=d and (2q_i+1)/q_i odd. For f_i, its two
summands have valuations d-2u_i and d+1-2u_i, so cannot cancel.

Choose a later same-k exit so large that, omitting inequalities for
zero coefficients,

    u_i > -v2(lambda),
    u_i > d-v2(mu),
    2u_i > d-v2(nu).                               (6)

This is possible since u_i->infinity. Every term of the interpolant
then has valuation strictly above d-2u_i. It cannot equal f_i.
The four columns (1,r_i,g_i,f_i) are independent. By (4), the output
of the rank-two coefficient kernel has rank two.

Thus both the bounded and unbounded cases force eligible four-exit
banks cofinally, without a density or return-gap assumption.

### Genuine initial rows and full content

The functional A is nonzero on K: embed any primitive three-exit
double-root vector, whose A is odd. Rank-two output makes evaluation
nonzero on K as well. Avoiding these two proper rational lines gives
an integral w with genuine initial polynomial and nonzero first
failure. For an integral kernel basis U,V, at least one of
U,V,U+V,U-V avoids both lines.

All such choices retain the one ordinary source and the complete price
(3). Since the initial leading term is -z A and each correction in
(2) is divisible by 2^(d+1), the first Smith invariant of the entire
image has dyadic valuation d: all leading entries are divisible by
2^d, and an embedded triple with odd A attains it. Every constant
coordinate is divisible by 2^(2d). No odd factor is discarded.

For a unique minimizing index i there is a complete image-index formula.
Let

    delta=gcd_(j<l) |n_j*n_l*W_jl|,
    V_i=product_(j<l; j,l!=i) W_jl.

The full rank-two image has index

    |z*c_i*2^u_i*(2q_i+1)*V_i| / delta.              (7)

Indeed append the leading and evaluated rows to C. Their determinant
is -z*c_i*2^u_i*(2q_i+1) times the three-column minor of (n^2,an,a^2)
off column i. That minor is the Vandermonde product V_i, up to sign.
Saturation divides by exactly delta, as in L4332. This proves (7),
including every odd factor. With u_0<u_1<u_2<u_3, its valuation is

    2d + (u_1+u_2-u_0)     if i=0,
    2d + u_2               if i=1 or 2,
    2d + u_3               if i=3.                   (8)

For the constant-k case the exact general determinant is
product n_i^2 times det(1,r,f,g), divided in absolute value by delta.
It has full rank by (6); this does not give an odd-content size bound.

For the bounded-depth application, L4315 supplies a cofinal permitted exit collection: at a
recurrent (h+1,h) pair starting at a, the corresponding exit is a+h+1.
The theorem applies inside this collection. It does not silently replace
the collection by all exits of a different orbit.
