---
name: theory/g1_tower/L3350_root_pinned_quotient/_proof
desc: Complete odd saturation preserves source precision; the root ideal fixes the perpendicular distance and the paid integer ceiling.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:10:00Z
---

# theory/g1_tower/L3350_root_pinned_quotient/_proof

***

## Source and metric conventions

Use the shortcut map with odd update (ax+eta)/2 and chart
Y_t=(a-2)x_t+eta. Its odd update is aY_t/2 and its even update is
(Y_t+eta)/2. Let e_m count the even steps after exactly m odd steps,
J_m=sum_(i<=m)e_i, and J_(-1)=0. Retain the coefficient at ordinal zero:

    f_m=eta 2^J_(m-1)(2^e_m-1),
    q0=2/a, S_m=sum_(i<=m)f_i q0^i,
    Y+S_m=2^(m+J_m)V_m/a^m.

Here V_m is the chart value just before odd step m+1. This is finite
iteration of the two chart updates, not a real infinite-sum assertion.
In the dyadic field the complete source satisfies Y=-f(q0).

At h_n=det(f_(i+j+1))_(i,j<n)!=0,
[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348's normal-cut lemma]]
gives a two-dimensional rational Pade space and an injective image map.
Give P the norms

    D_n(P)=sum_l |P_l| omega_l,
    E_n(P)^2=sum_l P_l^2 omega_l^2,
    omega_l=2^l a^(n-l).

The metric Q on the image is the norm of this unique rational lift.
Its integer odd saturation Lambda consists of images whose lift has
only odd denominators. Because the original image has full rank,
Lambda has index a power of two in Z^2. No coefficient gcd has been
substituted for this image saturation.

## Precision and the original-bank ceiling

For an integral pair Pf-C=O(q^(2n)), every nonzero residual term has
source index at least n, hence v2(f_m)>=J_(n-1). Its evaluation after
multiplication by a^n has valuation at least

    M_n=2n+J_(n-1).

The source coefficients have at least this valuation at every later
index, so the same assertion holds for the infinite dyadic residual.
Dividing an integral pair by an odd integer preserves it. Since the
resulting image is integral, every w in Lambda obeys

    Yw_1+w_2 in 2^M_n Z.

An image with a|w_1 and a not dividing w_2 has nonzero value at every
integer Y. For eta=1, positivity of the partial source gives

    |Yw_1+w_2|
      <=D_n(P)(Y+S_n),
    D_n(P)>=2^M_n/(Y+S_n).

This holds for the unique odd-denominator lift itself. It is also the
lower bound for integer lifts normalized by complete odd image content.
The inequality D_n<=sqrt(n+1)E_n gives the asserted lower bound for mu.
For eta=-1 replace the positive partial-source price by the corresponding
sum of absolute values; positivity has not been transported to that map.

The index exponent I of Lambda need not be the source precision. For
example the actual seed 97 at n=24 has an odd-image row
(1,885443715538058477470), whose value at Y=98 has valuation 68,
whereas I=70 and M_n=60. Crediting every value with all I bits is false.

For a cutoff k>=deg P, the more general current-value identity is

    a^k(YP(q0)+[Pf]_(<=k)(q0))
      =2^k sum_l P_l W_(k-l),
    W_m=2^J_m V_m.

Cancellation through k+ell gives precision at least
k+ell+1+J_(k+ell-deg P). This identity retains all preceding deposits.
In the positive-offset case, put A=aV_(n-1)/2. The even run at
ordinal n obeys 2^e_n V_n=A+2^e_n-1<2A, since its dyadic divisor
2^e_n divides the positive integer A-1. Consequently every nonzero
normalized pair at a normal cut also satisfies

    (D_n(P)/odd(gcd(w_1,w_2))) V_(n-1)
      > a^(n-1) 2^n.

The sharper original-source ceiling above needs no injectivity.
Injectivity under H1 enters only in
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349's additional bound S_n=O_Y(n+1)]].

## Root ideal and guarded metric

Write a Hermite basis of Lambda as (a2,b2),(0,c2), with a2,c2
powers of two. A general value is
u(a2 Y+b2)+v c2. Thus its ideal is g Z, where
g=gcd(a2 Y+b2,c2). Zero value requires c2/g to divide u, giving

    Lambda intersect Q(1,-Y)=Z c(1,-Y),
    c=a2 c2/g,  g>=2^M_n.

In weighted coefficient coordinates x_l=P_l omega_l, let Pi be the
kernel plane, one=(1,...,1), s_l=S_(n-l), and z=Y one+s. The image
is (<x,one_Pi>,<x,s_Pi>). Its dual metric is the Gram matrix of these
two projections. Rank two makes their wedge nonzero. Solving the two
linear equations, and then taking areas, yields

    ell=||c(1,-Y)||_Q=c|z_Pi|/|one_Pi wedge s_Pi|,
    d=2^I/|one_Pi wedge s_Pi|=ell g/|z_Pi|.

The root vector r=c(1,-Y) is primitive in Lambda and extends to a
basis r,v. The value L_Y(v) is plus or minus g. An image alpha r+beta v
is guarded precisely when beta is nonzero modulo a and
alpha c+beta v_1=0 modulo a. Both c and g are units modulo the odd
prime a. Every off-root image has perpendicular norm at least
g/|z_Pi|. For beta=1, choose the allowed alpha nearest the real
orthogonal projection; the parallel norm is at most a ell/2. Hence

    g/|z_Pi| <= mu <= sqrt(g^2/|z_Pi|^2+a^2 ell^2/4).

In particular, for the first successive minimum lambda_1,

    Y|one_Pi|+|s_Pi| >= |z_Pi| >= lambda_1 2^M_n/d.

This does not assume that the root is a shortest vector. Extra value
precision is v2(g)-M_n; it is I-M_n only when c=1.

## What area and determinant pinning do imply

For a=3, two independent image vectors of norm at most H give a
guarded vector of norm at most 2H. Repeated division by three, or
replacement v by (v-ku)/3 with k in {-1,0,1}, makes their determinant
a unit modulo three without increasing H. Odd saturation permits
these divisions. One final subtraction produces zero slope and nonzero
intercept modulo three. The corresponding factor for a=5 is three.

Gauss reduction gives lambda_2<=2d/(sqrt(3)lambda_1). Thus at a=3
the inequality

    (4/sqrt(3)) d (Y|one_Pi|+|s_Pi|)/(2^M_n lambda_1)<1

would contradict the nonzero-value ceiling. It is a sufficient
condition, not a necessary characterization. On an actual H1 source,
projection decreases norm and L3349 gives
|one_Pi|+|s_Pi|<=sqrt(n+1)(1+S_n)=O_Y(n^(3/2)). An area upper
estimate and an inactive-direction lower estimate remain separate inputs.

A different cross-cut argument has only a rationality conclusion.
Suppose M_i tends to infinity and nonzero integral vectors b_i satisfy
uY2+v=0 modulo 2^M_i at one Y2 in Z_2, together with

    |b_i|^2<2^M_i,
    |b_i||b_(i+1)|<2^min(M_i,M_(i+1)).

Adjacent determinants are divisible by 2^min(M_i,M_(i+1)) and
strictly smaller in absolute value, so they vanish. Write all b_i as
k_i(u,v) on one primitive integral line. The size condition gives
v2(k_i)<M_i/2+O(1), hence uY2+v=0 by increasing precision. If u=0,
divisibility instead forces |b_i|>=2^M_i, impossible. Thus Y2 is
rational. This conclusion does not exclude a positive integer bank.

## A finite duality obstruction

For the prefix 1^n 0 1^n, f=q^n modulo q^(2n) and
K_n=Z*1+Z*q^n. The image of c0+cn q^n is
(a^n c0+2^n cn,2^n c0), with squared norm
a^(2n)c0^2+4^n cn^2. Its determinant is -4^n, so the image already
has complete odd saturation. The guard requires c0 nonzero modulo a;
therefore mu=a^n, attained at P=1. Also

    lambda_1=2^n, lambda_2=a^n, d=(2a)^n.

For a=3 every positive realizer has Y=2^n r, with positive odd r
satisfying 3^n r+1=0 modulo 2^(n+1). Before odd step n,
V_(n-1)=2*3^(n-1)r. Thus the ratio between the exact normalized
minimum and its current-value floor is

    (mu/3^n) 3V_(n-1)/2^n=2r(3/2)^n.

There is no uniform logarithmic finite-prefix near-duality bound,
even at least positive realizers. Nor is cofinal balance established
as necessary: the finite metric is exponentially unbalanced. These
examples use changing words and seeds, and do not refute any fixed-bank
cofinal H1 assertion.

All algebraic identities transport to a=5 and eta=-1. The positive
3x-1 cycles lack the injectivity and cofinal rank used in the whole
target reduction. The required multiplier-five chart remains
Y=3x+1, hence Y=1 modulo three.
