---
name: theory/g1_tower/L3727_ternary_graph_mass_cascade/_proof
desc: Conditional Jensen, a cubic phase product and weighted convexity prove the exact cascade and its complete-energy normalization.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3727_ternary_graph_mass_cascade/_proof

All integrals use normalized Haar measure. Write W=1+|F|^2. Averaging
the spatial variable over q-th roots of unity kills exactly the terms
whose spatial exponent is not divisible by q. Thus, for q=3^k,

    V_k=1+sum_(r mod q) |sum_(t<N,x_t=r mod q) s^t u^x_t|^2.

In particular 1<=V_k<=1+N^2. The next weight is the average of three
rotates of this weight. Conditional Jensen gives delta_k>=0. For the
stated K, only diagonal terms survive, so V_K=N+1. Telescoping proves

    M_N=log(N+1)-sum_(k<K)delta_k.                         (1)

## Cubic phase and rational certificates

Let omega be a primitive cube root of unity and q=3^k. The three
rotates, under u -> exp(2 pi i j/(3q))u, are

    A+omega^j C+omega^(-j) conjugate(C),   j=0,1,2.

Their product is A^3-3A|C|^2+2 Re C^3. Each factor is at least one;
their arithmetic mean is A. Hence their product divided by A^3 is
P with 0<P<=1. Moreover C is a Fourier coefficient of the three
nonnegative numbers obtained by subtracting one from these weights,
so |C|<=A-1<A. Invariance of Haar measure gives

    delta_k=-(1/3)integral log P
           =(1/3)sum_(j>=1)integral (1-P)^j/j.            (2)

The interchange uses monotone convergence of nonnegative terms.

For r=|C|/A<1, P<=(1-r)^2(1+2r). The function

    -(1/3)log((1-r)^2(1+2r))-(8/9)r^2

vanishes at zero and has derivative

    2r(4r-1)^2/[9(1-r)(1+2r)] >= 0.

Consequently delta_k>=(8/9)integral|C|^2/A^2. If B>0, apply Jensen
to x^(-2) in the probability measure |C|^2/B to obtain

    delta_k >= (8/9) B^3/D^2.                            (3)

For the second certificate, U=A^3(1-P)>=0 and -log P>=1-P give
delta_k>=(1/3)integral U/A^3. If U0>0, Jensen for x^(-3) in the
probability measure U/U0 gives

    delta_k >= U0^4/(3U1^3).                             (4)

Both bounds are zero when C=0. If C is nonzero, strictness in the
arithmetic-geometric mean on an open set gives U0,U1>0. For exact
coefficient evaluation,

    U0=3D-2 Re constant(C^3),
    U1=3||CA||^2-2 Re constant(AC^3).

These signed expressions are retained; replacing them by unsigned
collision counts is not justified.

## Complete norm and normalization

For fixed u, V_k is a positive time Laurent polynomial. Multiply by
a suitable power of s, pair the reciprocal-conjugate roots, and choose
the roots outside the time disk to obtain a polynomial G_k, zero-free
on the closed time disk, with |G_k|^2=V_k and G_k(0,u)>0. A constant
weight is handled by its positive square root. This construction also
follows from the positive Fourier half of log V_k; it makes the
dependence on u continuous. There are no circle zeros because V_k>=1.

Set H_k=exp(-delta_k/2)G_(k+1)/G_k. Time Jensen gives

    V_k|H_k|^2=exp(-delta_k)V_(k+1),
    integral_u log|H_k(0,u)|=0.

The finite product H of these factors therefore satisfies

    integral log|H(0,u)|=0,
    ||H||^2+||HF||^2=(N+1)exp(-sum delta_k)=exp(M_N).    (5)

In particular the multiplier norm is included, since W>=1. At a fixed
finite prefix, continuity and absence of zeros allow finite time Taylor
and spatial Fourier approximations in both norms. Their positive
time-zero rows can be rescaled to restore zero logarithmic mean.
These approximants may have negative spatial exponents. Equation (5)
is not a statement about a polynomial normalized at the bidisk origin.
The logarithmic mass (1), independently of such approximations, is the
direct mass quantity used by the ordinary-source consumer.

For repeated states, sufficiently large K gives instead

    V_K=1+sum_x |sum_(t<N,x_t=x) s^t|^2.

On a p-cycle with distinct states and N=mp, this is
1+p|D_m(s^p)|^2, where D_m(z)=sum_(j<m)z^j. The original multiplier
1-s^p has norm squared two and its full graph product has norm squared
2p. Thus the signed period-three and quinary period-seven controls have
complete energies eight and sixteen. Neither (1) nor its distinctness
hypothesis discards those controls.
