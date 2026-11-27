---
name: theory/g0_cycles/L2961_first_contraction_split_denominators/_proof
desc: "The two rational fixed points at an interior first contraction have exact gap-controlled denominators, which ordinary source integrality need not remove."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:34:40Z
---

# theory/g0_cycles/L2961_first_contraction_split_denominators/_proof

***

Let a primitive positive ordinary cycle satisfy
3x_i+c=2^{e_i}x_{i+1}, with positive odd integer c. Root it at
m=min x_i and let j<K be its first coefficient contraction. Write
B=sum_{i<j}e_i, l=K-j, C=sum_{j<=i<K}e_i. Let S_1,S_2 be the unit
translations of the prefix and suffix and put
D_1=2^B-3^j>0, D_2=2^C-3^l.

## The two exact blocks

Primitivity and the strict minimum return condition give x_j=m+2kappa
with positive integer kappa. As in the elementary prefix sum estimate,
cS_1/2^B<cj/3. The two affine rows therefore yield

    cS_1=D_1 m+2^{B+1}kappa,
    cS_2=D_2 m-2*3^l kappa,
    0<kappa<cj/6.                                          (1)

Since cS_2>0, the second identity forces D_2>0. This positivity is
needed before calling S_2/D_2 a positive shorter fixed point.
The full conductor and translation compose as

    D=3^l D_1+2^B D_2,
    S=3^l S_1+2^B S_2,
    c(D_2S_1-D_1S_2)=2D kappa.                             (2)

Both shorter rational fixed points are positive and satisfy

    zeta_1=cS_1/D_1=m+2^{B+1}kappa/D_1>m,
    zeta_2=cS_2/D_2=m-2*3^l kappa/D_2<m.

The minimum m is their positive weighted average, with weights
3^l D_1 and 2^B D_2.

## Exact reduced denominators

Each D_i is coprime to six. Taking gcds in (1) therefore gives

    denominator(zeta_1)=D_1/gcd(D_1,kappa),
    denominator(zeta_2)=D_2/gcd(D_2,kappa).                  (3)

The smaller target is ordinary exactly when D_2 divides kappa.
Real strict decrease does not supply that divisibility; clearing its
denominator changes its forcing. Even if it is integral, a proposed
countercycle descent must separately exclude the trivial unit target.

If phases zero and j share h past exponents and future exponent weight F,
subtracting their shared affine rows gives

    2^{F+1}3^h divides 2kappa < cj/3.                       (4)

The dyadic and triadic factors are coprime. The extra dyadic factor two
comes from the odd terminal labels. For unit forcing (4) only forces
j>6*2^F*3^h; it is not a contradiction for unbounded j.

The two logarithms are also fully charged. With L_1 and L_2 the sums of
log(1+c/(3x_i)) over the prefix and suffix respectively,

    B log2-j log3=L_1-log(1+2kappa/m)>0,
    C log2-l log3=L_2+log(1+2kappa/m)>0.

Their sum is the full-cycle logarithm. It does not remove the unknown
integer gap or prove D_2 divides kappa.

## Literal ordinary controls

For c=19, the cycle through m=5 has word (1,1,2,4,3). Its first
contraction is j=4 with kappa=1, D_1=175 and D_2=5. The smaller fixed
point is 19/5, while the larger is 1387/175. Both exact denominators
in (3) are nontrivial.

For c=181,m=11, the retained word has K=40, first contraction j=22,
kappa=3, common future weight zero and past length one. Its denominators
are 518374754279 and 2198635835063. Thus it even satisfies the unit-sized
gap window kappa<j/6 while retaining two nonintegral shorter targets.
It is an offset control, not a unit countercycle: its forcing and
normalized minimum cannot be omitted.

The shared evidence retains both complete words and verifies (1)--(4).
It also enumerates the declared finite domain: odd 1<=c<400 with 3 not
dividing c, minima below 4000 and odd period at most 4000. There are
845 cycles, 405 with interior first contraction. In 374 interior cases
the smaller target is nonintegral, in 240 both are nonintegral, and in
226 the two shared contexts are empty. These finite facts do not refute
a unit-only supplier. The general proof is the algebra above and is
author-recorded, without independent review.
