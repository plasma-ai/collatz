---
name: theory/g1_tower/L12395_complete_image_kernel_cutoff/_proof
desc: A whole odd-dual cutoff separates image-kernel restrictions from the Schur quotient.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12395_complete_image_kernel_cutoff/_proof

***

Fix one full class, with difference lattice Gamma in the declared JOINT
embedding. Let L0=ker(I_G|Gamma), V0=span L0, and let

    sigma=lambda_1(L0*),
    mu_I=min{||v||: v in the full odd dual, v perpendicular to V0}.

The second quantity is the odd-dual minimum of the orthogonally projected
quotient Gamma/L0, in its **Schur metric**. It is not the Euclidean minimum
of a raw two-dimensional image. Thus every coefficient cost needed by the
quotient has already been retained. If L0=0 take sigma=infinity.

For EVERY full odd dual vector v, either v vanishes on L0 and has norm at
least mu_I, or its projection to V0 is a nonzero element of L0*, and has
norm at least sigma. Conversely the annihilator class is a subset of the
full class. Therefore

    min(sigma,mu_I) <= mu <= mu_I.                       (P1)

In particular mu=mu_I when mu_I<=sigma. If mu_I<sigma, every minimizing
dual vanishes on L0. At equality there can be minimizing nonvanishing
directions; the coupled control in the finite evidence attains this tie. This proof covers
all old directions and integral extensions, not a chosen dual witness.

The complete literal image kernel has a useful exact description:

    ker I on K(n,N) = (3z-2) K(n-1,N).                  (P2)

Indeed Q(2/3)=R(2/3)=0 implies integral divisibility of both polynomials
by the primitive polynomial 3z-2, by Gauss's lemma. Multiplication by
3z-2 preserves the exact order of QF-R, since its constant coefficient
is nonzero. Conversely the displayed products have zero image and the
required contact order. On full padded coefficient l2 norms this
multiplication has singular values between1 and5: on the unit circle
1<=|3z-2|<=5, and Parseval applies. This comparison concerns the
coefficient norm with its declared weight; it is not a free comparison
to the lower-grade joint metric.

Here K(n,N) means integral pairs with deg Q<=n, deg R<n and QF-R=0 mod z^N; I_G=3^G(Q(2/3),R(2/3)). Since an image-zero vector has value zero, the image kernel in Gamma is the image kernel of the full contact lattice.

**Verification record.** Author-recorded complete proof. The quotient metric and exact minimizing restrictions are checked on both lattice controls and twelve finite contact classes; no universal H1 cutoff follows.
