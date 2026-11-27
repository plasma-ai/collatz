---
name: theory/g1_tower/L12066_single_volume_compression_ceiling/_proof
desc: "Author proof: A single lattice-volume bound for a positive pencil cannot improve the original determinant margin; individual compression shapes remain outside the bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12066_single_volume_compression_ceiling/_proof

***

For full-row-rank C, both A_C=CAC^t and B_C=CBC^t are positive
definite. The matrix B_C^(-1/2) A_C B_C^(-1/2) has k positive
eigenvalues lambda_i. Therefore

    det(C H(M) C^t)=det(B_C) product_(i=1..k)(1+lambda_i M).

It has degree k, every coefficient is positive, and its coefficients
are integers. In particular P has degree n and positive coefficients,
so H_1(P)=P(1)=det G.

Transform the row lattice by G^(1/2). Its Euclidean covolume is
D sqrt(det G). Minkowski applied to a cube, followed by a limit from
strictly larger cubes, supplies a nonzero row c with
cGc^t<=n(det G)^(1/n)D^(2/n). The positive linear polynomial
cH(M)c^t has raw coefficient height cGc^t and fixed divisor at least
2^V. If its full content is h, primitive reduction loses v2(h) from
that divisor and log2(h) from its height. Since log2(h)>=v2(h),
its primitive margin is at least Delta.

The same entrywise divisibility also implies, for every member M of
the class,

    2^(nV) divides det(J H(M) J^t)=D^2 g P_0(M).

By the definition of the exact fixed divisor,

    nV <= 2v2(D)+v2(g)+nu.

Subtract log2 det G+2log2 D and use v2(D)<=log2 D and
v2(g)<=log2 g. Since H_1(P_0)=det G/g, this gives

    nV-log2 det G-2log2 D <= nu-log2 H_1(P_0).

Division by n and subtraction of log2 n proves the ceiling. Equivalently,
the exact integer inequality is

    2^(nV) H_1(P_0) <= 2^nu det(G) D^2.

The proof retains the odd parts of both contents and lattice indices;
it does not set them to one. A particularly short direction may beat
the volume guarantee. No bound on the actual best compressed margin,
and no impossibility theorem for charged compression, follows.
