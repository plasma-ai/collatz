---
name: theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_proof
title: "Proof of the filtered boundary and index formulas"
desc: "Exact sequences identify the missing modular lifts; contracting quotient maps charge their true image index."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Proof of the filtered boundary and index formulas

***

Use the notation of [L9950](_index.md). All coefficient spaces carry their
usual Euclidean metric. The empty lattice has covolume one.

## The origin block and boundary certificates

The exponent differences are

$$\Phi(h+1)-\Phi(h)=h+\epsilon_{8n+h}.$$

Consequently all exponents are nonnegative and their zero set is an
interval contained in $\{-1,0,1\}$. Its largest element $b$ is one if
$\epsilon_{8n}=0$, and zero otherwise. Number the columns in $J$ by
$k=j-b$, $1\le j\le n$. If $i>j$, then $i-k=i-j+b>b$, so the entry at
zero vanishes. If $i=j$, it is one. This proves the triangular assertion,
including full polynomial row rank over every field. The free constant
coordinates on $J^c$ determine the whole constant vector integrally.

For integer polynomial rows $R_j$ of individual degree $D_j$, write
$a_j=9^{D_j}R_j(8/9)$. Any primitive integer relation among the $a_j$
reduces to

$$
\sum_j c_j R_j(0)=0\pmod 8,\qquad
\sum_j c_j8^{D_j}[Y^{D_j}]R_j=0\pmod 9.
$$

The primitive coefficient vector remains nonzero modulo each prime.
Independence of constants modulo two, or of the leading rows modulo three,
therefore rules out a rational relation. No rank assumption at infinity is
used. In the second test, each row uses its own degree.

## The two filtered obstructions

The inclusion $M_D/pM_D\hookrightarrow U_D$ is injective: coefficientwise
division by $p$ preserves an integral solution of $TR=0$. Hence
$\dim S_D=k_D$. Both multiplication by $Y$ and degree inclusion preserve
the integral-lift subspaces and induce the stated quotient maps.

Evaluation at zero has kernel $YU_{D-1}$ on $U_D$. Division by $Y$ gives
an isomorphism

$$
(S_D\cap YU_{D-1})/YS_{D-1}\simeq\ker y_D.
$$

Taking dimensions proves

$$
\dim\{R(0)\bmod p:R\in M_D\}
=k_D-k_{D-1}-\dim\ker y_D. \tag{1}
$$

Extraction of the coefficient of $Y^D$ instead has kernel $U_{D-1}$,
and the same argument with ordinary inclusion proves

$$
\dim\{[Y^D]R\bmod p:R\in M_D\}
=k_D-k_{D-1}-\dim\ker i_D. \tag{2}
$$

The predictable-degree formula gives $k_D-k_{D-1}=r$ for $D\ge d_*$.
Thus a full constant image modulo two is equivalent to injectivity of
$y_D$ at two, not to vanishing of the whole lifting quotient. At three,
injectivity of $i_D$ gives full rank at the common top degree. It is a
sufficient version of the certificate allowing different row degrees.

## Charging the origin image

Let $\mathcal J_j\subset\mathbb Z^r$ be the free-constant image of $M_j$.
The exact kernel of this projection is $YM_{j-1}$: zero free constants
force every constant to vanish by the triangular origin block, and
polynomial division by $Y$ remains integral. The kernel is primitive,
since the image is torsion-free. Multiplication by $Y$ is an isometry
of coefficient vectors. Extend a basis of this primitive kernel to a
basis of $M_j$ and project the added basis vectors orthogonally. The
block volume identity gives quotient covolume $\mu_j/\mu_{j-1}$.
For $j\ge d_*$ this quotient has dimension $r$.
Free-constant projection is a contraction, so

$$I_j\le\mu_j/\mu_{j-1}.$$

The images increase with $j$, hence each $I_j$ for $d_*\le j\le D$ is
a positive multiple of $I_D$. Multiplication and $\mu_{d_*-1}\ge1$ give

$$I_D^{D-d_*+1}\le\prod_{j=d_*}^D I_j\le\mu_D.$$

Choose $a_D$ independent original rows of $C_D$. They have the same
rational kernel and each has at most $2n+1$ entries equal to one. The
integer kernel covolume equals their Gram volume divided by the positive
gcd of their maximal minors. Indeed, dividing the row exterior vector
by that gcd gives primitive integer exterior coordinates. Their Hodge
dual gives the primitive coordinates of the saturated integer kernel;
the exterior Euclidean norms yield the stated identity. Hadamard's
bound therefore gives

$$\mu_D\le(2n+1)^{a_D/2}.$$

The maximal-minor divisor is charged, never assumed to be one. If
$D=O(n^2)$ and $D-d_*\ge\eta n^2$ for a fixed $\eta>0$, the bound yields
$\log I_D=O(n\log n)$. It controls a quotient index; it says nothing
about the cost of choosing an integral representative in each affine
fiber. That missing height is not supplied by the orthogonal quotient.
