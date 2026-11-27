---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/all_scalar_prices
title: Complete odd-scalar prices and moving exit floors
desc: |
  Exact scalar congruences and a rank-two canonical optimization over every odd scalar.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Complete odd-scalar prices and moving exit floors

***

**Standing.** Complete author arguments; no independent review or Lean
verification is asserted. The moving fixed-fraction consequence is
[[theory/g2_divergence/L4348_fixed_fraction_return_price/_index|L4348]]. The full target supplier remains open.

Use one ordinary shifted source z>=2 and P_t=(a_t,E_t),
P_t(z)=2^t z_t. A first-return bank at T with span S consists of
v=(v_0,...,v_S) satisfying sum_j v_j z_(T+j)=0. Its original
prefix coefficients are 2^(S-j)v_j and its price is their l1 norm.
The first output has the same coefficients on P_(T+j+1). Its
leading coefficient is odd exactly when v_S is odd; this is genuineness.
The scalar target coordinates below are (A,E) with F=(A,2^L E-zA),
L=T+S+1. Require E!=0 and keep the full two-coordinate content.

[[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_index|L4345 supplies the short-return image and price]];
[[theory/g2_divergence/L4346_long_c_paid_first_shift_image/_index|L4346 supplies the long-return canonical reduction]].
Their uses, including the allowed distortion, are explicit below.

## Primitive-direction scalar arithmetic

Fix a first-return endpoint L=T+S+1 and put m=3a_T. Write a prospective
primitive direction as

    f=(u,2^L n-z u),   u odd, n!=0, gcd(u,n)=1.

Equivalently n=2^(N-L)d, N>=L, and d is odd and nonzero. Every genuine raw
representative of this direction is F=s f with s odd; orient its sign so
s>0. Its full content is exactly s, its primitive precision is L+v2(n),
and its quality is

    Q(f)=2^(L+v2(n))/(|u|+|2^L n-z u|).

Put a=gcd(m,u), m'=m/a, and u'=u/a. Since m divides s u, necessarily
s=m'j. This leading-coordinate condition must be imposed before the
conductor condition.

### Short C: a complete all-scalar price comparison

L4345 has image (m Z) x (c Z), with c odd and prime to three. A scalar is
admissible exactly when

    s=s_short*j, j positive odd,
    s_short=m' c/gcd(c,m'n)
           =m' c/gcd(c,d).

The second equality uses c coprime to six. The target is
(k,E)=(s u/m,s n). Define

    D(u,n)=|u|/m+|n-mu*u/m|,
    mu=(2u_C-1)/(2^(r+3)*3^(e-1)),

where u_C is L4345's first C state and e,r are its two E-run lengths.
L4345, applied to every preimage at every admissible scalar, gives

    B_all(f) comparable_(e,r) y+s_short*D(u,n), y=z_T.       (A)

Proof: at scalar s the two-sided price comparison is
y+sD(u,n). Every positive allowed s is at least s_short, and the least
scalar itself has the stated upper lift. The constants depend only on e,r,
and pd gives e<=V and 3r<=5e+2, so they depend only on V there.
This proves (A) after minimizing.

(A) is a norm comparison, not the assertion that the least scalar attains
the exact integer minimum. Its original-prefix dependence is explicit in
m and in the cancellation slope

    gamma=m*z/2^L,
    mu-gamma=3(E_T/2^T)/2^(S+1)-1/(2^(r+3)*3^(e-1)).

Thus the admissible three-primary content, the residual conductor, the
dyadic failure, and the price cannot be chosen independently.

### Long C: the exact scalar congruence

Use L4346's e>=1, k>=2, p=3^e, h=3^(e-1), b=2^k,
q=y/2^e, w=z_(T+e+k), and c=c_star. Its image condition is

    E=theta*k0 mod c,   A=m*k0,
    theta=q*(2b)^(-1) mod c.

All scalars of f are exactly

    s=s_long*j, j positive odd,
    s_long=m' c/gcd(c,m'n-theta*u').                       (B)

Indeed k0=j u' and E=m'j n before the remaining divisibility is imposed.
There is no deletion of the three-part of c. This also proves that every
primitive direction with u odd and primitive precision at least L occurs
after an odd scalar, with its preimage price still to be paid.

**Scope.** These formulas give the complete admissible scalar set.
They do not force useful directions to occur at
a beneficial original price as T moves.

## Exact all-odd-scalar optimization for the long-C image

The raw-target minimizer in L4346 leaves an infinite scalar choice. That
choice can be included exactly, without scanning a bounded scalar list.

For the fixed primitive f above, use the canonical parameters
(X,V,D) of L4346. They satisfy

    k0=2bX+2hV+3hD,
    E=qX+(1-w)V+(w/2)D,
    H=2qX+2(w-1)V+wD.

The direction condition uE=mn*k0 is the single homogeneous equation

    (u*q-2bmn)X + (u*(1-w)-2hmn)V + (u*w/2-3hmn)D = 0.   (C)

Genuineness is exactly D odd. Every integer solution of (C) with D odd is,
up to overall negation, an admissible positive odd scalar of f, and every
such scalar has a canonical preimage. The output cannot vanish:
n!=0 and D odd imply k0 odd and E=s n!=0.

Fix integers u_0,...,u_(e-1) with
sum_t 2^(e-1-t)3^t u_t=1, using the endpoint Bezout solution
(u_0,u_(e-1)) when e>1 and u_0=1 when e=1. Put
lambda_e=sum_t 2^(e-t)|u_t|. The canonical state coefficients are
X u_t on the initial E block, then V+H,-V-2H,D on the last three
positions, and zero elsewhere. Their overlaps are absent for k>=2.
The canonical original price is the l1 norm of the four integral coordinates

    W(X,V,D)=(lambda_e*b*X, 4*(V+H), 2*(V+2H), D).       (D)

The map W is injective. Compute a full integer basis of the rank-two kernel
of (C) by Bezout: if its row is (a,b,c), put d=gcd(a,b)>0,
choose a*r+b*s=d, and put d0=gcd(d,c).
A full basis is (b/d,-a/d,0), (-cr/d0,-cs/d0,d/d0).
The first two entries of the row cannot both vanish: q>0,1-w<0
would require opposite signs for the same ratio mn/u. Every integer
solution has last coordinate divisible by d/d0, and subtraction of the
second basis vector reduces to the first; this proves saturation.
Then Gauss-reduce it using the ordinary Euclidean inner
product of these four paid coordinates. Write the reduced basis as U,V and
its Gram entries as g11,g12,g22. Then

    g11<=g22, |g12|<=g11/2,
    Delta=g11*g22-g12^2 >= (3/4)g11*g22.

The last-coordinate parity is a nonzero functional on this lattice, so
one of U,V is odd there. Its l1 price is at most 2*sqrt(g22). Choose such
an initial admissible candidate of price B0. Any better iU+jV must obey

    j^2*Delta/g11 <= norm2(W(iU+jV))^2 <= B0^2,

and consequently |j|<=2. For each of these at most five j values, parity
either excludes the slice, allows every i, or fixes i modulo two. On that
progression, price is a convex sum of four absolute values of affine
functions. The progression points immediately on both sides of each real
zero, with a default point for a flat case, contain an exact minimizer.

This proves an exact algorithm over the infinite set of all odd scalars and
all canonical lifts. If P_all is this minimum and B_all the minimum over
the entire original coefficient bank, L4346 gives, after minimizing over
scalars as well,

    B_all <= P_all <= C_e*B_all,
    C_e=max(lambda_e*3^(e-1)/2,7).                         (E)

No scalar is fixed to the least image lift. For e=1,k=2 the canonical
coordinates are the whole original kernel, so the algorithm gives the exact
original minimum, with no distortion.

### Exact counterexample to least-scalar minimization

On z=62, T=0 the states through the first return are 62,93,47,24,36.
Here e=1,k=2,L=4,m=3,c=3,theta=2. For primitive f=(1,2), n=4,
the least admissible scalar is 9, whose exact minimum original price is
239. Scalar 81 instead has the exact all-scalar minimum 33, attained by

    v=(1,-3,-1,11),
    62-3*93-47+11*24=0,
    F=81*(1,2),  w=324,  B=8+12+2+11=33.

Its first failure is nonzero, final coefficient odd, full content 81, and
primitive precision six. A larger scalar gives a cheaper primitive
direction on the same seed and same prefix.

There are also improvements close to the consumer ceiling. At
z=4092,T=18,e=4,k=2,L=25, primitive f=(524799,6140) evaluates to 2^31.
The least scalar 6561 has canonical minimum 74994319; scalar 2355399 has
canonical minimum 1895769, and Q=2^31/530939>0.9z. These are exact
canonical minima, with the whole-bank scope (E), not claimed whole-bank
equalities for e=4. Its original state-coefficient vector is
(5140,0,0,-1542,183546,-388594,43101).

The first test covered 1150 fixed directions: 254 have a strictly cheaper
scalar than the least one. An additional 534 retained near-ceiling cases
have Q>=0.9z; 50 improve the least-scalar price. Independent bounded raw
coefficient enumeration on ECCE at budget 41 agrees on all 28 primitive
directions it finds. Fixed-target affine-line minima also agree at every
selected scalar. These are finite author checks of the proved algorithm.

Some dramatic gains are scaled ordinary prefixes. For example the cheap
last C/E pair (-w,2w-1) outputs (4w-3)P_(T+S), at price 4w-1.
Such an output must not be counted as a new primitive certificate. The
driver retains both original coefficients and primitive directions so this
comparison is available.

### A moving first-return price floor

One can also obtain a lower bound for every genuine initial root in a
long-C bank, without prescribing its primitive direction. Compress an
arbitrary original coefficient vector to X,V,D,H as in L4346. Let B_E and
B_C be its original prices on the initial E block and on the C block.
Then

    b|X|<=3^(e-1)*B_E/2,
    |V|<=B_C/2,  |H|<=B_C/2.

Its genuine initial local root multiplier is

    K=2bX+2pV+pD,

which is odd. Since pq=bw-b+1, exactly

    pH=wK-2*((b-1)X+pV).

Therefore

    w <= p|H|+2(b-1)|X|+2p|V|
      <= 3^(e-1)*B_E+(3/2)*p*B_C
      <= (3/2)*p*B,

and every genuine root costs B>=2w/3^(e+1). On the final CC-E positions,
the state coefficients (w,-2w,1) give an initial zero and first failure
w/2, at original price 1+8w. Hence the minimum genuine first-failure price over the
whole long-C bank is comparable_e to its actual exit height w.

This survives arbitrary odd scalars. Under e<=V it has V-only constants,
but w may be much smaller than the original anchor y when k is large.
Under DIV both heights tend to infinity along cofinal anchors. There is
no supplied bound comparing the long digit-root price to this first-return
price on the same support. L4338's inexpensive root has a different, longer
support; compressing it to this bank for free is not authorized.

**Scope.** The all-scalar optimization and moving exit-height lower bound
are proved at author standing. They do not
provide the opposite DIV+H2 upper estimate needed for a contradiction.
