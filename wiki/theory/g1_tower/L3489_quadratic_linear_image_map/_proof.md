---
name: theory/g1_tower/L3489_quadratic_linear_image_map/_proof
title: Proof of the quadratic-to-linear image map
desc: |
  Complete author-recorded argument with its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Proof of the quadratic-to-linear image map

***

Let f have integral nonnegative coefficients, c0=f(0), and let the
integer polynomials A1,C,B satisfy

    H=A1 f+(p q-2)C f^2-B=O(q^(M+1)),
    deg A1,deg B<=L, deg C<=L-1, M>=L.

Here p is a positive odd multiplier and theta=2/p. Write

    g=f-c0, h=ord g,
    V=[C f]_(<L), U=c0 C+V,
    P=A1+(p q-2)U,
    Btilde=B+(p q-2)c0 V,
    Nlin=min(M+1,L+h).

If g=0 set h=infinity. The image map is integral and linear in A1,C.
Both P and Btilde have degree at most L. Since
V=c0 C+[C g]_(<L), direct expansion gives the exact identity

    P f-Btilde
       =H-(p q-2)(C g-[C g]_(<L))g
       =O(q^Nlin).

Thus P belongs to the full linear carry kernel K_(L,Nlin), and
Btilde=[P f]_(<=L). At theta the extra factor vanishes, so

    (p^L P(theta),p^L Btilde(theta))
       =(p^L A1(theta),p^L B(theta)).

This preserves the actual evaluated pair, not merely its rational slope;
its full evaluated gcd, primitive pair and actual-root exception are
therefore unchanged. No independent tail bank is introduced. The cutoff
can fall to L+1; the map does not preserve the original long zero window.
A carry ceiling applied through this map must hold uniformly in Nlin>L.

## Finite correction norm

For a polynomial R of degree at most L put

    D_L(R)=sum_i |R_i| 2^i p^(L-i),
    F_L=sum_(n=0)^L f_n theta^n.

These are finite expressions. Positivity of the f_n and truncation give
D_L(V)<=F_L D_L(C). Since p theta+2=4,

    D_L(P) <= D_L(A1)+4(c0+F_L)D_L(C).                 (1)

This is a bound on the correction norm, with its explicit factor. It is
not a bound by the evaluated norm |a|+|b|.

For the positive 3x+1 orbit of one integer, keep N=x0+1 fixed and let
Omega_L denote the normalized carry at its Lth zero-indexed odd time.
The finite carry identity in L3480 gives

    N+F_L=N Omega_L.

Also c0=2^E0-1<N and Omega_L>=1. Consequently (1) becomes

    D_L(P)<=D_L(A1)+4N Omega_L D_L(C).

The ordinary original-prefix carry estimate applies to this P:

    |aN+b| <= N Omega_L D_L(P)
       <= 4N^2 Omega_L^2 W_L(A1,C),
    W_L(A1,C)=D_L(A1)+D_L(C).                         (2)

Indeed Btilde=[Pf]_(<=L), and the preserved image gives

    aN+b=3^L sum_(i=0)^L P_i theta^i (N+F_(L-i)).

The positive finite prefix identities N+F_j=N Omega_j and
Omega_j<=Omega_L give the first inequality by the triangle inequality.
No image rank assertion is required. Here a=3^L A1(theta),
b=3^L B(theta), so this is exactly the original affine evaluation.

If d=gcd(a,b)>0 and z=(a,b)/d, then for aN+b!=0,

    2^v2(Nz1+z2) / (W_L(A1,C)/d) <= 4N^2 Omega_L^2.   (3)

Equivalently the numerator before full-content division is
2^v2(aN+b)*d_odd. The norm estimate also holds for rational
coefficients, by the same triangle inequality. For any rational lift of
a fixed primitive image z, the nonzero integer Nz1+z2 therefore gives
2^v2(Nz1+z2)<=4N^2 Omega_L^2 W. Infimizing over all those lifts
preserves this inequality and gives a positive quotient norm. This is
the quotient norm of this quadratic kernel, with coordinates A1,C.

## Conditional uniform consequence

Suppose the distinct positive-integer prefixes of this same 3x+1 orbit
satisfy sum_(i<t)1/x_i<=K, uniformly in t. This is an explicit additional
hypothesis here. No source claim about its truth is needed for the
finite map or inequality (3).

Put x0=N-1 and A_t=3^o/2^t, where o is the number of odd steps. Dividing
each shortcut step by its homogeneous multiplier gives the exact product

    x_t/A_t=x0 product_(i<t, x_i odd)(1+1/(3x_i)).

The assumed reciprocal bound and 1+u<=exp(u) imply

    x_t/A_t <= (N-1)exp(K/3).

Since x_t>=1, the normalized carry obeys

    Omega_t=(x_t+1)/(N A_t) <= C_N=2(N-1)exp(K/3)/N.

Thus (3) has the uniform upper ceiling

    4N^2 C_N^2 = 16(N-1)^2 exp(2K/3).

An unbounded cofinal nonzero lower gain in this particular W quotient
norm would contradict that ceiling. A divergent orbit has distinct
prefixes, but their reciprocal bound remains a stated premise of this
corollary. Repeated cycle prefixes are outside that premise. This uniform implication needs no subpolynomial estimate.

The earlier signed envelope instead optimizes
2^T*d_odd/(|a|+|b|). No uniform bound on

    inf_lifts W_L(A1,C) / (|a|+|b|)

is established. An unbounded gain for that earlier statistic is therefore
not transferred to (3). This missing primitive lift-height estimate, or
a direct lower supplier in the W norm, is the exact remaining interface.
The explicit correction factor in (1) does not bound that distortion.

## Checks and scope

The `util/linear_map.py` module in the linked evidence reconstructs 18 full integer coefficient kernels
and tests all 169 basis vectors. It verifies the finite kernel cutoff,
both evaluated coordinates, full gcd, and (1). The actual positive-integer
controls also check the finite carry inequality (2). Five image vectors
are zero and 142 tested integer-control vectors lie on the actual root;
those are retained as zero evaluations, never used for a nonzero gain.

The algebraic map and (1) hold for p=3,5 and both offset signs, with the
signed affine slope e*p^L A1(theta) in the e-offset identity. The
uniform consequence is conditional on the stated reciprocal bound for
distinct positive 3x+1 prefixes. No such bound is assumed for multiplier
five or the minus map.
The seed-seven root
Delta(s)=9(s-7)/4096 is not discarded.

The statement is an original-image map and a conditional upper ceiling.
It supplies neither a small primitive lift nor a nonzero lower gain on
every H1 word. It is not a proof of L527 or a strictly weaker K claim.
