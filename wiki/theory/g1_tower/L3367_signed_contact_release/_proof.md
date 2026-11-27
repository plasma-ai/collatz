---
name: theory/g1_tower/L3367_signed_contact_release/_proof
desc: "Exact signed root, transverse and shear evolution under contact and degree release, with a finite actual deep-block counterexample."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:11:24Z
---

# theory/g1_tower/L3367_signed_contact_release/_proof

***

## Source geometry and the three retained parameters

Let a>=3 be odd and eta in {1,-1}. Let e_0 be the initial even gap,
e_m the gap after odd ordinal m, J_m=sum_(i<=m)e_i and J_-1=0.
Retain f_m=eta*2^J_(m-1)*(2^e_m-1), S_m=sum_(i<=m)f_i(2/a)^i,
and image w=a^n(P(2/a),[Pf]_(<=n)(2/a)),
and weighted coefficient Hilbert norm. Write z_m=2^(n-m)*a^m*P_(n-m),
for m=0,...,n. The contact and image matrices in these coordinates are

    A_(j,m)=f_(m+j)/(2^(n-m)*a^m), 1<=j<N-n,
    T_(m,:)=(1,S_m).

The full initial coefficient and every intervening gap are retained.
Assume that the image of ker A has real rank two. Its minimum squared
lift norm is the positive-definite matrix Q. At integer test bank Y
use r=(1,-Y), t=(0,1) and define

    alpha=Q(r,r), theta=Q(r,t)/alpha,
    gamma2=Q(t,t)-Q(r,t)^2/alpha=detQ/alpha.

For a row w=(u,v) and its bank value z=Yu+v,

    Q(w,w)=alpha*(u+theta*z)^2+gamma2*z^2.          (1)

The signed shear theta affects rounding along the bank root. The
determinant and root/transverse ratio alone do not determine that cost.

## Contact update

Let L be the old minimum lift and F its zero-image fibre. For a new
contact h, put b(w)=h(Lw), delta=||h restricted to F||_*^2. The old
minimum lift is orthogonal to F. If delta>0, canceling b(w) costs
exactly b(w)^2/delta in squared norm, achieved by the appropriate
multiple of the Riesz vector of h on F. Hence

    Q'=Q+b*b^t/delta.                             (2)

This re-derives the real metric part of
[[theory/g1_tower/L3357_adaptive_contact_payment/_index|the full contact payment interface]].
If delta=0 and b is nonzero, image rank drops to one; if both are
zero, the row is redundant. Neither is assigned a finite update (2).

Put p=b(r), q=b(t) and

    R=p^2/(delta*alpha), B=(q-theta*p)^2/(delta*gamma2).

These are nonnegative. Expressing b in the coordinates (u+theta*z,z)
of (1), the matrix determinant lemma and direct substitution in (2)
give the exact identities

    alpha'=alpha*(1+R),
    detQ'=detQ*(1+R+B),
    gamma2'=gamma2*(1+R+B)/(1+R),
    theta'=theta+p*(q-theta*p)/(delta*alpha*(1+R)),
    (alpha'/gamma2')/(alpha/gamma2)=(1+R)^2/(1+R+B).          (3)

The signed product p*(q-theta*p) cannot be recovered from R,B alone.

## Degree release with the full fibre retained

Increase (n,N) to (n+1,N+1). The embedding P->qP/2 preserves its
image and weighted norm. In z coordinates the old columns are
isometric; multiply the new contact rows by two to recover the
old convention. The newly added column and image are

    c_j=2*f_(n+1+j)/a^(n+1), t_new=(1,S_(n+1))^t.

Suppose the old rows A are independent. Set

    z0=-A^t*(AA^t)^(-1)*c,
    kappa=1+||z0||^2, v=t_new+T^t*z0.              (4)

With no contact rows, z0=0 and kappa=1. Every new constrained vector
is (x+s*z0,s), x in ker A. The two summands are orthogonal since
z0 is in the old row space; its image is T^t*x+s*v and its squared
norm is ||x||^2+kappa*s^2. Therefore

    Q_new^(-1)=Q^(-1)+v*v^t/kappa,
    Q_new=Q-Q*v*v^t*Q/(kappa+v^t*Q*v).            (5)

If old rows are dependent, a relation lambda^t A=0 must also be
imposed on the new column. A relation with lambda^t c nonzero forces
the new coordinate to zero; then there is no added degree of freedom
and Q_new=Q. If every relation kills c, one may use an independent
row basis and (4). Discarding relations without this check is invalid.

Define p=rQv, q=tQv and now

    R=p^2/(kappa*alpha), B=(q-theta*p)^2/(kappa*gamma2).

Resolving v in the same two orthogonal channels of (1), or applying
(5) directly, gives

    alpha_new=alpha*(1+B)/(1+R+B),
    detQ_new=detQ/(1+R+B),
    gamma2_new=gamma2/(1+B),
    theta_new=theta-p*(q-theta*p)/(kappa*alpha*(1+B)),
    (alpha_new/gamma2_new)/(alpha/gamma2)=(1+B)^2/(1+R+B).   (6)

Products of (3) and (6), with their signed shear increments, describe
every finite mixed path on which the stated rank conditions hold.

## An actual deep block with negative ratio change

Generate the full shortcut source from seed 4095, Y=4096. Its initial
odd depth is twelve; in source gap coordinates e_1=...=e_11=0 and
e_12=4. At degree n=16 start with no extra contact, N=17, and
add the twelve contact rows through N=29. The exact source constraints
hold at each ordinal. The retained executable witness computes the
endpoint metrics as rational matrices from the complete coefficient
kernels and checks

    1/8 < (alpha/gamma2)_(16,29)/(alpha/gamma2)_(16,17) < 1/6.       (7)

Each of the first eleven zero-gap updates decreases the ratio; the
twelfth deposit does not repay their product. Its displayed base-two
logarithm is about -2.769693433; only the exact inequalities (7)
support the conclusion. This refutes a universal nonnegative-gain
rule for a complete deep block, including its following even gap.
It does not refute a cofinal estimate on an actual H1 orbit: this
finite actual orbit is not such an example.

An explicit repair releases a degree after every contact or after
each third contact, paying (6). The resulting endpoints are (28,41)
and (20,33); both still have ratio factor below one. Their tested
nonroot rational lifts have paid margins approximately -0.246291
and -0.758382, compared with -1.189404 without releases. These are
the full one-norm costs of exact Euclidean-minimizing directions,
not global minima of the contact one-norm. Negative values do not
refute another lift or L1467.

## Arithmetic payment and controls

A metric update alone supplies no integral or dyadic saving. At
each selected endpoint retain its independent parity congruence
Gamma_e from the full source. If a rational lift of w has denominator
b, including an even part, its cleared image is b*w. With g=gcd(w),
divide the complete endpoint content b*g, leaving effective precision
e-v2(g), cost D(P)/g and the unchanged full original-source price.
In particular the one-bit change in an elementary precision formula
under P->qP/2 is not an unpaid gain for an old image.

All algebra retains a=3,eta=-1 and a=5,eta=1. Only congruences of
one actual integer bank produce the nonzero integral-value ceiling;
formal positive prices do not. Exact checks include 356 nonredundant
rank-two contact updates across 24 declared cases, and 77 independent
degree releases across 18 mixed paths. The deep-block witness is
reproduced by exact rational inequalities. The proof is author-recorded,
without independent verification. The missing H1 size and selection
estimate is not implied by these identities.
