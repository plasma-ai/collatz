---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/image_content
desc: |
  Exact image dividends and weighted rows leave a nonroot class gap;
  a simple ternary formula is false at the matching cut sixty-four.
tags: []
sources: []
created: 2026-10-28T16:36:45Z
updated: 2026-10-28T16:36:45Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/image_content

The [generic width estimate](width.md) uses a guaranteed divisor.
The actual dividend can be larger. For a full-row-rank integer matrix
C with m rows and an integer evaluation row ell,

\[
v_3\gcd\ell(\ker_{\mathbb Z}C)
 =v_3\Delta_{m+1}\begin{pmatrix}C\\\ell\end{pmatrix}
      -v_3\Delta_m(C).
\]

A unimodular column change puts C in the form (H,0). Every nonzero
(m+1)-minor of the enlarged matrix includes the m columns of H and
one free coordinate of ell. Their gcd is therefore det(H) times the
gcd of those coordinates. This proves the identity over the integers,
not merely for a rational kernel basis.

## Additional dividends and weighted coefficient rows

Bounded modular Smith elimination gives the following exact coordinate
ideals for the complete original image at anchor i=64. Each extracted
pivot has valuation below the working precision; a zero pivot from
insufficient precision is treated as failure.

| h | tested r | slope order | intercept order | guaranteed G | extra common order |
|---|---|---:|---:|---:|---:|
| 8 | 1,2,4,7 | 2445 | 543 | 528 | 15 |
| 12 | 1,3,6,11 | 2466 | 802 | 768 | 34 |
| 16 | 1,2,4,8,15 | 2493 | 1053 | 992 | 61 |
| 24 | 1,3,6,12,23 | 2570 | 1530 | 1392 | 138 |
| 32 | 1 | 2681 | 1979 | 1728 | 251 |

No all-order growth law or independence of r is inferred. The extra
divisibility is nevertheless exact and must be included in any test
of the actual price.

A separate repair weights the complete integer coefficient kernel by
its actual original triangle norm. At each degree j use weights

\[
\begin{aligned}
A_j &: (3^S+E_i)2^{dj}3^{(d-1)(N-j)},\\
B_j &: 2^{T-d}2^{dj}3^{(d-1)(N-j)}.
\end{aligned}
\]

After reduction, every row is unweighted exactly, checked in every
contact equation, evaluated at the literal original source, and divided
by its full gcd. Its residual order is recomputed after division.
The best returned margins are:

| i | h | r | residual order | norm bits | margin |
|---|---|---|---:|---:|---:|
| 16 | 8 | 2 | 322 | 326 | -4 |
| 16 | 16 | 4 | 536 | 559 | -23 |
| 64 | 16 | 4 | 3189 | 3810 | -621 |
| 64 | 24 | 6 | 3768 | 4234 | -466 |

All forty returned forms have same-sign coordinates and are unpaid.
This is not a minimum over all rows or their combinations. Reducing the
complete rank-two image is a stronger operation than reducing a chosen
coefficient basis.

## A simple ternary recurrence is false

For p=q=i and degree N=2i-1 the full integral original images have
the following exact three-orders:

| i | raw index | common content | primitive index |
|---|---:|---:|---:|
| 4 | 72 | 35 | 2 |
| 16 | 576 | 285 | 6 |
| 64 | 6912 | 3446 | 20 |

Thus the proposed primitive exponent 2*sqrt(i)-2 fails at i=64,
where it predicts 14. The raw index follows
[[theory/g1_tower/L3325_wide_contact_image_stabilization/_index|L3325's exact full-image formula]].
The common content is additional arithmetic, not determined by that
index. The smaller cases (i,q)=(16,8),(64,32) give respectively
(raw,common,primitive)=(400,159,82),(4672,1979,714).

The local computation can use just the backward block. At
N=p+q-1, split the pair into its terms below p-1, including the
forward-determined coefficient B_(p-1), and z^(p-1) times a degree-q
backward pair with constant B equal to zero. This is an integral
decomposition because f_0=0. Multiplication by the evaluated
a^(p-1) is a unit at three. Put K=d-1. The backward image contains
3^(Kq)(3^S,E_i), from its constant A polynomial. Its slope ideal
has order at least S. When its computed determinant order equals
S+Kq, its vertical ideal has order at most Kq and hence contains
(0,3^(Kq)).

The omitted forward coefficients evaluate to x,y divisible by 3^(Kq).
Subtracting a multiple of the displayed constant-A image from their
pullback (3^S x,E_i x+2^(T-d)y) leaves a vector in that vertical
ideal. Thus the backward block already gives the full three-primary
image. This proves the reduction used in the table. At (64,64) its
coordinate orders are 3446 and 3448, and its determinant order is
6912. No failed large matrix calculation is needed as evidence.

A weaker asymptotic estimate remains open. The bounded perturbation
e_k=k^2/2+O(1) suggests local determinant recurrences, but tied leading
terms can cancel. A unique-leading-permutation argument cannot be
assumed, and the failed exact formula does not rule out a weaker bound.

## The numerical kernel and source-root fibre differ

At a reduced nonzero evaluation a/b, an integral polynomial vanishing
there is divisible in Z[z] by bz-a. For degree N>max(p,q), dividing
both A and B by this factor preserves the forward contact order and
lowers the allowed backward degree by one. Thus the numerical zero-image
kernel is exactly (bz-a) times the degree-(N-1) contact lattice.
This is Gauss's lemma applied to both polynomials; the factor is a
unit at zero over Q and has degree one at infinity.

That quotient does not remove a form whose numerical image is
nonzero but whose value at a particular integer M is zero. Every
full-rank integer image has a nonzero multiple of (1,-M), for every
integer M. Stabilization guarantees a lift, not a short coefficient
lift or an inexpensive positive nonroot class.

The false index-only price inference has an explicit fixed-integer
control. Take constant jets f=g=M, M>0, and N=p+q. The equations say
B+MA=c z^p. The complete image is exactly

\[
I_N=\{(u,v)\in\mathbb Z^2:Mu+v\equiv0\pmod m\},
\qquad m=|a|^p b^q.
\]

For the reverse inclusion choose a degree-N Bezout polynomial with
cleared evaluation u, and then choose c to set the prescribed residual.
The image retains (1,-M). A point with u>0,v>=0 has
u+v>=m/max(M,1). For M=1 its positive price is exactly m, attained
by (1,m-1), rather than a constant times sqrt(m). Odd saturation
has the same example with m replaced by its binary part.

Even the normal constants f_0=0,g_0=1/2 retain roots at the same
M=1 or M=7, by the rational-function controls in L3325. Those jets
are algebraic controls, not Thue moments or actual H1 words. A repair
must use the arithmetic of the actual complete source. Both a cofinal
nonroot class estimate and the separate transfer to arbitrary H1 remain
open after the finite degree bound.
