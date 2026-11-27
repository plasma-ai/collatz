---
name: theory/g2_divergence/L4914_ecce_exit_paid_primitive_image/_proof
title: Proof of L4914
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4914

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

## Prefix identities and the coupled head-tail constraint

X1 is correct. For an initial evaluated zero,

    F_1=F_0+2 sum_E c_j P_j+(sum_C c_j 2^j)(0,1),
    F_1(y)=-sum_C c_j 2^j(2y_j-1).

X2 is also correct. At k, w=y_k and w(Y)=P_k(Y)/2^k,

    P_j(Y)=a'_(j-k)P_k(Y)+2^k E'_(j-k)
          =2^k P'_(j-k)(w(Y)),                 j>=k.

They follow directly from the two branch recurrences and composition.
The exact checks cover 2,563 initial-zero instances of X1 and 10,260
prefix compositions for X2, including both controls.

Prefix composition alone supplies no height or price comparison for a
coupled head-tail row.
In particular, a head-tail decomposition of F_0(y)=0 imposes

    G_0(w)=-(head contribution at y)/2^k,

which need not be zero. Thus the tail is generally NOT an initial-zero
row in the class whose price the exit calculation addresses. Both the
evaluated head cancellation and the coefficient cancellation in F_1 remain.
The price-37 row below is an explicit example: its tail at index k alone
has G_0(w)=2(w-1)w, not zero.

There is no general monotonicity of quality under adding forms. At source 2,
the forms (1,1) and (-1,2^20-1) have qualities 1/2 and 2^-20, while their
sum (0,2^20) has primitive quality 1. This elementary example is not claimed
to lie in a genuine bank; it identifies the absent inequality. The bank's specific joint constraints must actually be used to obtain such a bound.

**Standing:** X1 and X2 proved. The deduction closing all mixed head-tail
repairs is unsupported. The repaired obligation is to estimate the FULL
coupled image, its preimages, nonvanishing and both primitive coordinates.

## A complete fixed-root exceptional image

Put k=K+4 and take an actual source

    y=(2^k(w-1)-2)/9,

where w is even and the numerator is divisible by 9. For K>=3 its word
is ECCE C^K and the exit at k is w. In particular K=3 mod 6 and
w=2 mod 18 give a convenient family. The prefix pairs are

    P_0=(1,0), P_1=(3,0), P_2=(3,2), P_3=(3,6),
    P_j=(9,2^j+2), 4<=j<=k,
    P_(k+1)=3P_k.

For EVERY initial zero on support 0,...,k, put

    D0=sum_(j>=4)c_j,
    A0=s+2c_0+6c_3,
    r=2(c_1+c_2)+6c_3-2D0,
    a=A0+18c_k,
    J=9c_k-2s(w-1),
    delta=9r-2(A0-2s).

The complete first output is

    F_1=(a,-2sy+r+(2^k+4)c_k),
    9F_1=(9a,2a+2^k J+delta),
    9F_1(y)=2^k((w-1)a+J)+delta.                  (B1)

The bounds |a|<=27B and |delta|<=72B are immediate coefficient bounds.
The extra term comes from replacing the fictional last C output
(9,2^(k+1)+2) by the actual E output 3P_k. Consequently, if
delta!=0 and 72B<2^k, then N=v2(delta). The exceptional delta=0
class must be retained with its actual content.

### The fixed-root exceptional slice is exactly two-dimensional

Restrict F_0=9(1,-y) and delta=0. Then a is divisible by 9; write
a=9u. The genuineness condition makes u odd, and set
v=c_k-2(w-1). Equation (B1) becomes

    F_1=(9u,2u+2^k v),              u odd, v in Z.     (B2)

Conversely, EVERY such pair has an original preimage on 0,...,k with
F_0=9(1,-y). Thus (B2) is the complete output image of this fixed-root
exceptional slice, not a claim about the minimum cost of the whole kernel.

Here is a constructive proof that also pays for the preimage. Start with
the row c* on positions 0,1,2,3,k-2,k-1,k having coefficients

    (6w,-w,5w/2,-w/2,6(w-1),-9(w-1),2(w-1)).       (B3)

Direct substitution gives

    F_0(c*)=9(1,-y),
    F_1(c*)=(5w-3)(9,2),
    B(c*)=27w-17.                                  (B4)

Let U_3=-3e_3+e_4 and V=-2e_1+3e_2-e_3. The initial polynomial
of each is zero. For R=U_3-6V and the last carry
S=-2e_(k-2)+3e_(k-1)-e_k,

    F_1(R)=(18,4),       B(R)=34,
    F_1(S)=(-18,-2^k-4), B(S)=6.

For any odd u and integer v, choose

    b=(u-(5w-3))/2-v,
    c=c*+bR-vS.

It gives exactly (B2), with original-price upper bound

    B(c)<=27w-17+34|b|+6|v|.                       (B5)

Every preimage in this fixed-root exceptional slice also satisfies

    B>=|u|/3,       B>=|v+2(w-1)|.                 (B6)

The first inequality uses the actual leading coefficient; the second is
the compulsory last coefficient c_k. These bounds do not claim to solve
the all-preimage or all-odd-scalar optimization problem.

The first failure is explicit:

    F_1(y)=2^k h,       h=(w-1)u+v.                 (B7)

It is nonzero exactly when h!=0. No real limit or numerical drift is used
to decide this. If h=0 this is a second evaluated zero, not a nonzero
certificate.

### Full original-seed content, without discarding either coordinate

Let this anchor y=z_T belong to ONE ordinary positive original source z.
Put

    m=9a_T, C=9E_T+2^(T+1), D=2^(T+k),
    f=(m u,C u+D v).

This is the full source pullback of (B2), and f(z)=D h. Let
g0=gcd(u,v)>0, u0=u/g0, v0=v/g0. Since u0 is odd and coprime to v0,

    g=gcd(f)=g0*gcd(m,C u0+D v0).                  (B8)

The second factor is a power of three, with all multiplicities retained.
Indeed gcd(u0,C u0+D v0)=1, because D is a power of two. Therefore
the remaining gcd is exactly with m=3^(e_T+2). This is the numerical
content of this particular complete image; it is not a universal bound
on all return forms. The factor g0 is not discarded from the preimage
price: the affine fixed-root lift (B5) does not scale linearly with it.

For h!=0, the primitive quality is exactly

    N=T+k+v2(h),
    Q=2^N*g/(m|u|+|C u+D v|).                     (B9)

Integrality also gives g|h, since g is odd and divides f(z)=D h.
That is the consumer-side divisibility constraint, not a lower bound
on the numerator or an upper bound on the denominator supplied by H2.

There is an exact comparison with ordinary prefix reconstruction. Let
(A,B_1) be any primitive pair with A odd and D dividing Az+B_1. Put

    t=m/gcd(m,A), u=tA/m,
    v=t(Az+B_1)/D-(w-1)u.

Then u is odd, v is integral and (B2)'s original pullback is exactly
t(A,B_1). The identity used is m z+C=D(w-1). Thus this fixed-root
slice reaches EVERY such primitive precision-lattice direction after an
odd scalar, with the explicit original lift (B5). This does not say that
the least scalar t minimizes price: larger odd multiples can change the
affine preimage cost. Nine exact lifted directions, including an actual
E predecessor and C predecessors, are retained in the regenerated `ecce_images.json` output.

The test checks 2,142 full pullbacks, including actual C predecessors of
each anchor and E predecessors where integral. Every check uses one
ordinary seed for its prefix, anchor, row and exit. Formal relations,
the entire odd content and the first-failure test are kept separately.

### What the repair achieves, and the family it excludes

For w=2, c* has price 37 for EVERY K=3 mod 6. Its support ends at
k=H+3, whereas L4349 ends at H. Its primitive output is (9,2), so

    Q_y=(9y+2)/11,      d=1.                       (B10)

Thus the finite search's price-101-to-117 rows at H+8 are not minimum-price
witnesses. The stronger uniform statement (B10) is proved by the displayed
row, not extrapolated from the samples. The 36 direct family checks extend
through K=99; the algebra covers every K in the stated progression.

Taking u=1,v=-(w-1) gives a second evaluated zero. At w=2 its coefficient
price is exactly 99, independently of K, and

    F_0=F_1=9(1,-y),
    F_2=(147,214-9*2^k).

The first nonzero primitive quality in this selected delayed family is
32*g2/(9*2^k-67), where g2=gcd(147,214-9*2^k) is either 7 or 49.
It tends to zero. The price-y/6 delay obstruction in L4349
therefore does disappear on the wider support; this particular repaired
row still does not supply useful height.

For the entire direction v=0 in (B2), original-seed pullback has primitive
pair (9a_T,C). Its additional odd content is ONE: C is nonzero modulo 3.
Its residual cofactor and quality satisfy

    d=w-1,       Q_z<=z/(w-1).                     (B11)

Under DIV the exits w of cofinal such windows tend to infinity, so this
selected exit direction has Q_z tending to zero. This is a valid
DIV-conditioned exclusion of one row family. It leaves v!=0, changed
supports, additional zero constraints and other actual words open.

**Post-mortem.** The bounded-exit control correctly diagnoses the role of
the periodic tail. It does not refute wider support as a mechanism. The
repair gives a complete paid two-coordinate slice, and (B11) identifies
which part must be abandoned. The live arithmetic is the joint choice of
u,v, their paid preimages, the moving C,D phase and the full gcd (B8).
The actual-H2 occurrence condition for useful choices is still absent;
arbitrary H2 does not even force the special word ECCE C^K. This slice is
a tested interface, not a proposed restriction of the whole win to it.

## Original-price comparison

For the fixed-root slice above, every preimage satisfies

    B >= 9y/(2^k+2) >= w/3.                           (P1)

F_0 has constant coefficient -9y; the largest available prefix constant
is 2^k+2. Together with (B6), this gives |u|<=3B and
|v|<=B+2(w-1)<=7B. The explicit lift (B3)-(B5) consequently gives

    (w+|u|+|v|)/13 <= B_min(u,v)
                          <= 112w+17|u|+40|v|.        (P2)

The constants are independent of K, w, the original prefix and direction.
This solves minimum original price up to absolute factors, not its exact
integer value. For a primitive source pair (A,B') let t0=m/gcd(m,A)
and (u0,v0) be its lift in the fixed-root construction above. Every admissible positive odd scalar
is t0 times a positive odd integer. Applying (P2) gives the same comparison
for the all-scalar minimum with scale w+|u0|+|v0|. Least scalar need not
minimize the exact price; it is sufficient up to these factors.

Thus bounded original price cannot follow this slice through exits tending
to infinity. Growing-price suppliers and wider supports remain allowed.
No limiting real-deposit premise was needed. There are 300 exact checks.
