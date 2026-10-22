---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/controls
title: Complete fibers and delayed characters on qualifying sign windows
desc: |
  Exact original-coordinate certificates reject fixed-shift polynomial
  transport and, on the larger window, the whole least-positive-sum plane.
  Mixed remainders with only the modular sum fixed admit paid escapes.
  A duplicated window defeats the whole linear-remainder family and has
  a paired-coordinate repair. None decides source-uniform selection.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Complete fibers and delayed characters on qualifying sign windows

***

These are author-recorded finite calculations by Plasma AI. The literal
input and all checking algorithms are retained in [the evidence](evidence/_index.md).
Every lower bound below is over the stated complete integral family. A
tall basis by itself would prove no such lower bound.

## Source, actual jumps and qualification

The literal source has 9217 signs. The first 1711 are the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|qualifying prefix used for
the rational-basis comparison]]; the remaining signs and their generation
recipe are included in the owned literal input. The checker uses the signs,
not an external generator or a cached verdict.

| r | p | Pre-jump length n | Old order | Post order | Order on all 3r-1 differences |
| --- | --- | --- | --- | --- | --- |
| 570 | 5 | 1139 | 569 | 571 | 855 |
| 570 | 23 | 1138 | 569 | 570 | 855 |
| 3072 | 5 | 6142 | 3071 | 3072 | 4608 |
| 3072 | 23 | 6142 | 3071 | 3072 | 4608 |

The recurrence certificates prove these orders, each actual jump, both
same-prime ranks, and 5L_p(3r-1)>=6r-5. No arbitrary nonprincipal
window is substituted for the required jump.

The integer comparison 243^250>2^1981 proves beta>231/250. The complete
signed-run scan maximizes 1750R-231(i+k). Its maximum at both levels is 14035,
attained at i=8,k=7,R=10 with the positive sign. The scans cover 731867
and 21238215 maximal signed runs, respectively. Maximal runs suffice: inside
one, increasing length and moving the start earlier can only increase the
score. Thus E_r<14035/250<r/10 at both levels.

The proof of [[theory/g2_divergence/L809_principal_block_certificate/bounded_score_extension|L809's
bounded-score continuation]]
is not needed to check a finite window. Its precise role is to put any
prescribed finite prefix inside one computable aperiodic source with
eventually E_r<r/10. It does not give unbounded bad windows. The finite
negative conclusions below therefore refute the indicated all-level
estimates, not eventual or favorable-subsequence selection.

## Retained positive and negative controls

The r=570,p=5 order-569 exact rational lift is inconsistent: its coefficient
and augmented matrices have ranks 569 and 570 modulo 3. This is retained as
a convention control, not reopened as a possible construction.

| r,p | Common denominator bits | Complete constant-plane basis heights in bits | Sums modulo p | Whole plane above 2^(5r) |
| --- | --- | --- | --- | --- |
| 570,5 | 4464 | 2236,2237 | 4,4 | No; both vectors meet rate 9/2. |
| 570,23 | 5735 | 2874,2874 | 0,1 | Yes. |
| 3072,5 | 31536 | 15771,15772 | 4,4 | Yes. |
| 3072,23 | 38386 | 19199,19199 | 8,3 | Yes. |

Signs and the particular reduced basis do not affect the whole-family
certificate. At r=570,p=5 the primitive section obtained by setting the free
coefficient to zero has 4466-bit height, content one and nonzero character;
it exceeds rate 5. The complete plane gives the positive repair shown above.

For each negative constant plane, let u,v be the exact reduced ORIGINAL
basis, with A=||u||^2<=B=||v||^2 and 2|C|=2|<u,v>|<=A. For integers
x,y not both zero,

```text
||xu+yv||^2>=A(x^2-|xy|+y^2)>=A.
```

The checker proves A>(2r+1)2^(10r). Therefore every nonzero vector has
height above 2^(5r). The constant plane is saturated by the construction
proof, so primitive normalization cannot evade this conclusion.

At p=5 the complete m=1 lattice instead has three independent vectors
with heights 1490,1491,1492 bits at r=570 and 10514,10515,10515 bits at
r=3072. Their characters are respectively 3,2,3 and 3,3,1. Each satisfies
H^2<=2^(9r). This is a rank-three partial rational space, not the full
rank-(r+1) kernel.

## Complete shifted fibers

Use the two displayed complete constant-plane inputs Q at p=5, with
constant remainder t=Q(1). For each, impose the new remainder exactly tX
in the complete m=1 lattice. Projecting its complete parameter basis to
the two remainder coordinates and applying a checked unimodular Hermite
change proves that the whole fiber is b+Z v. No finite box is used.

Put N=||v||^2 and choose j nearest to -<b,v>/N. The vector q=b+jv
satisfies 2|<q,v>|<=N, and

```text
||q+zv||^2-||q||^2=2z<q,v>+z^2 N>=0,       z in Z.
```

This proves its global squared-norm minimum, including every correction U
in the transport equations.

| r | Input | Input height bits | Fiber minimum squared-norm bits | K=1+2(2r+1)W |
| --- | --- | --- | --- | --- |
| 570 | 0 | 2236 | 8940 | 1989905 |
| 570 | 1 | 2237 | 8933 | 1989905 |
| 3072 | 0 | 15771 | 63086 | 60688021 |
| 3072 | 1 | 15772 | 63085 | 60688021 |

In all four cases the exact minimum exceeds (2r+1)(K H(Q))^2. Thus
the [polynomial consecutive-transport estimate](reduction.md) fails on
the whole proposed repair family. Every member has the same nonzero
literal sum t as its input. The negative domain is the shifted affine
fiber, not the already rejected constant plane.

Allowing the scalar t to vary gives the complete monomial-remainder
plane R=tX. At r=570 it has 2235/2237-bit paid basis vectors. At r=3072
both reduced heights are 15772 bits and the complete Gauss lower bound
again exceeds rate 5. Here the leading coefficient of G is a unit, so
primitive normalization stays in that family.

## Allowing both coefficients but fixing the literal sum

The sum row of the complete m=1 lattice has image2Z. A unimodular
Hermite change therefore gives the entire fiber Q(1)=2 as
b+Z u+Z v, where u,v span the whole literal sum-zero plane. Gauss-reduce
that plane and write

```text
A=<u,u>, B=<v,v>, C=<u,v>, D=<b,u>, E=<b,v>,
B_perp=B-C^2/A>=3A/4,
y_*=(CD-AE)/(AB-C^2).
```

For each y in {floor(y_*),floor(y_*)+1}, take x nearest to
-(D+Cy)/A and check ||b+xu+yv||^2. These two candidates contain a
global minimum. Indeed, if J is the continuous real minimum, rounding
y_* and then x gives a value at most J+(A+B_perp)/4<J+B_perp.
Every other integer y has |y-y_*|>=1 and costs at least J+B_perp.
This proves completeness over the infinite affine plane.

At r=570 the minimum has 2234-bit height and 4474-bit squared norm. At
r=3072 it has 15769-bit height and 31545-bit squared norm, and its exact
squared norm exceeds (2r+1)2^(10r). Thus EVERY linear-remainder vector
of literal sum 2 exceeds rate 5 there. Any such integer kernel vector is
primitive: its content divides2, while dividing content 2 would give an
integer kernel vector of odd sum, impossible since every row of M is
odd modulo 2. This is a whole-family obstruction to this normalization,
despite the three paid mixed escapes.

## The modular simultaneous repair

Use the complete index-5 character kernel of the m=1 lattice and exact
rounding of the first constant-plane input. The [rounding identity](reduction.md)
proves an actual integer output with the same residue 4.

| r | Output height bits | Original squared-norm bits | Whole trace budget |
| --- | --- | --- | --- |
| 570 | 1491 | 2987 | T<=4*2^(9r). |
| 3072 | 10515 | 21037 | T<=4*2^(9r). |

The checker also verifies the complete primitive extension, its nonzero
p-torsion target, and equality of the tangential-plus-normal cost to this
original norm. The first trace contraction comparison is exact. These
checks demonstrate that modular freedom repairs these finite fibers.
They prove neither contraction at all remainder degrees nor an unbounded
source-level rate. That gap remains in the [editable proof map](_index.md).

## A complete delayed-character family

The [duplicated-source account](phase_delay.md) retains a third literal
window at r=6143,p=5,n=12284. Its old/post/full orders are 6142/6143/9214,
and its complete signed-score numerator is 28532<25r. Projection of the
ENTIRE m=1 lattice onto a primitive line gives squared norm at least N/2,
where N has 63083 bits and N/2>(2r+1)2^(10r). Thus every escaping member
exceeds rate 5. This also rejects its precise local contraction estimate (P),
using a complete old character-kernel basis and exact original trace.

The m=2 family contains two independent integral lifts of height 15768 and
15769 bits, sums 4 and 1 modulo 5, with H^2<=2^(6r). The projection and
lift are proved over the entire families, and every displayed vector is
checked in the original order equations. This repairs the same input
within rate 3; it supplies neither a full rational kernel span nor an
unbounded theorem. The [general block reduction](block_reduction.md)
states the quantitative extension and its fixed-source limitation.

**Verification record.** Exact finite author evidence with the complete
literal input, integral reconstruction, original norms and character
certificates. No independent or infinite-quantifier verification is claimed.
