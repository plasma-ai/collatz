---
name: theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/_proof
desc: "Leading-digit density and uniformly convergent affine series, with exact quotient and common-top-subspace reductions."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T22:41:00Z
---

# theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/_proof

Use one positive initial state z(1)=s and affine digit maps
G_b(z)=A_b z+c_b. Positive definiteness makes Q comparable
to the Euclidean squared norm. Every k>=2 gives the literal
native segment

    C^i(2^k-1)=3^i 2^(k-i)-1,   0<=i<=k.                    (1)

The source states before the last step are positive odd integers
at least three. Weakness therefore bounds the endpoint's squared
norm by a constant times the source's squared norm plus O(k).
There is no claim that the successive segments form one orbit.

## 1. Leading binary cylinders occur infinitely often

Put alpha=log_2 3. This number is irrational, since a rational
equality would give 3^b=2^a for positive integers a,b. The forward
orbit of an irrational circle rotation is dense: pigeonhole
approximation supplies an arbitrarily small nonzero rotation
step, in either direction, from a positive iterate. Its successive
multiples form an arbitrarily fine mesh of the circle. The same
argument after any initial shift proves infinitely many visits
to every interval.

A prescribed finite leading binary pattern of 3^k is an interval
condition on the fractional part of k alpha. Choose a smaller
interval in its interior. Subtracting one from 3^k then preserves
that pattern for all sufficiently large such k. Hence every
finite binary cylinder after the leading one occurs in
3^k-1 for arbitrarily large k. Interior intervals avoid the
binary boundary ambiguity.

## 2. Uniform expansion

Let M_i=A_(b_i)...A_(b_1) along a digit stream. The assumed
inverse-product bound gives uniform convergence of

    F_beta(z)=z+sum_(i>=1) M_i^(-1)c_(b_i),                   (2)

with tails O(sigma^(-L)). For a finite word, its partial sum
equals M_L^(-1) times the resulting actual affine state. In
particular F_beta is continuous in the stream and has coefficient
I in the initial state z.

Choose r with max(1,rho(A1))<r<sigma^alpha. Powers of the
homogeneous odd affine map give ||z(2^k-1)||=O(r^k), absorbing
any Jordan factors by the strict inequality. From (1),

    ||M_L^(-1)z(3^k-1)|| <= C sigma^(-L) r^k -> 0,

where L=floor(log_2(3^k-1))=alpha k+O(1). Uniform convergence
and the cylinder property in Section 1 show F_beta(s)=0 for
every infinite stream beta.

The first-digit recursion is

    F_(b beta)(s)=A_b^(-1)F_beta(G_b(s)).

Both F_(b beta)(s) and F_beta(s) are zero; since (2) has
coefficient I in its state argument, G_b(s)=s for b=0,1.
All actual states are therefore s. Then W=L+Q(s) fails the
native edge 3->5. This proves the uniform-expansion exclusion.

In particular any pair A_b=rho O_b, with rho>1 and O_b
orthogonal in a common norm, satisfies the hypothesis with
sigma=rho and rho(A1)=rho<rho^alpha. A fixed change of norm
does not affect the conclusion for a positive quadratic readout.

## 3. A common conformal quotient

Suppose a common invariant subspace S has induced quotient
linear maps rho O_b, rho>1. Assume explicitly that the full
source states z(2^k-1) are O(rho^k). Apply the endpoint bound
from (1) to their quotient components. Their normalized inverse
products have norm rho^(-L), so Section 1 and the quotient
version of (2) force every quotient affine map to fix the
quotient of s. Thus every actual state lies in s+S.

The full-source growth assumption is essential to this argument.
A conformal quotient alone does not supply it if the remaining
coordinates can grow faster on the all-ones sources.

## 4. A common conformal top subspace with uniform slower quotient

Write the digit maps as

    x'=R_b x+C_b y+a_b,  y'=D_b y+d_b,
    R_b=rho O_b,  rho>1,

with every lower product bounded by C eta^length for
1<eta<rho. The lower affine states satisfy y_i=O(eta^i),
uniformly in the stream for bounded initial states. Set
R_[i]=R_(b_i)...R_(b_1). Then the normalized upper state is

    R_[L]^(-1)x_L=x_0+sum_(i=1)^L R_[i]^(-1)(C_(b_i)y_(i-1)+a_(b_i)).    (3)

The series converges uniformly, with tail O((eta/rho)^L).
Its limit F_beta(x,y) is affine in the initial state, continuous
in beta, and has coefficient I in x. The full source states
on the all-ones words are O(rho^k), by the same block bounds.
The endpoint estimate from (1) and rho^(-L) normalization give
F_beta(s)=0 for all beta, using Section 1.

For any finite leading prefix p, splitting (3) at its end gives

    F_(p beta)(s)=R_p^(-1)F_beta(z(1p)).

Therefore F_beta(z(n))=0 for every actual positive numeral n
and every continuation beta. Fix one stream gamma. Its equation
is the affine graph x=-K_gamma y-e_gamma. This graph contains
the entire reached affine hull, so that hull has dimension at
most dim(y). The hull itself is invariant under both digit
maps because it is the affine hull of actual reached states.

Restrict Q to that hull, choose affine coordinates on it, and
complete the positive quadratic form. The readout becomes a
positive definite quadratic form in the new state plus a fixed
constant. Removing the constant preserves weakness, producing
the same format in smaller dimension. This is an exact reduction,
not merely vanishing of a leading asymptotic coefficient.

Individual lower spectral radii are insufficient. The matrices

    D0=[[1,2],[0,1]], D1=[[1,0],[2,1]]

each have spectral radius one, but D0 D1 has eigenvalue
3+2sqrt(2)>4. Their joint per-letter growth therefore exceeds
two. Taking a top rate rho=2 would not give the uniform slower
quotient used in (3).

## Scope and controls

The proof uses actual leading digits of finite positive integers,
and uniform convergence on every continuation. A 2-adic tail
without a leading digit cannot replace this input. No theorem
here promotes periodic rate equalities to a conformal invariant
flag, or handles a continuously varying invariant bundle without
the common block decomposition and uniform bounds.

The finite segments and their positive prefixes are specific to
3x+1. Negation alone does not transport this argument to positive
3x-1 numerals. Global existence of a weak proper value for 3x-1
would itself require a boundedness premise; bounded cycles do not
supply it. Both bounded 3x-1 and 5x+1 cycles permit constant weak
values, and no finite growth segment is taken as a divergence proof.
