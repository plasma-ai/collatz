---
name: theory/g1_tower/L12290_native_image_jet_cokernel/_quotient
desc: Real and integral prices of whole native image fibers, the quotient dual and the exact Euclidean correction formula.
tags: []
sources: []
created: 2026-10-29T12:15:00Z
updated: 2026-10-29T12:27:02Z
---

# theory/g1_tower/L12290_native_image_jet_cokernel/_quotient

This is author-recorded linear algebra. It neither bounds the correction
uniformly nor asserts that a chosen class escapes the actual source root.

Eliminate \(Q_0\) using the first \(n\) contact coefficients. Let
\(q\in\mathbb Z^m\), \(m=4(n-1)\), list every coefficient of
\(Q_1,\ldots,Q_4\), and let \(Aq=0\) be the remaining contact rows.
Let \(E\) send these coefficients, including the determined \(Q_0\),
to all five original image coefficients. Put
\[
 S=\ker_{\mathbb R}A,\quad K=S\cap\mathbb Z^m,\quad
 U=K\cap\ker E,\quad W=S\cap U_{\mathbb R}^{\perp},\quad
 \Lambda=\operatorname{proj}_W K.
\]
Both kernels are saturated. Their rational equations show that their real
spans are the corresponding real kernels. The projection induces a
bijection from complete image classes to \(\Lambda\).

For \(v\in E(K)\), define
\[
 p_{\mathbb R,1}(v)=\min_{x\in S,\ Ex=v}\|x\|_1,
 \qquad
 p_{\mathbb Z,1}(v)=\min_{x\in K,\ Ex=v}\|x\|_1.
\]
The real price has the linear-programming dual
\[
 p_{\mathbb R,1}(v)=\sup_{\eta}\eta v,
 \qquad \inf_y\|E^T\eta+A^Ty\|_\infty\le1.          \tag{1}
\]
This is the ordinary dual obtained by splitting each coefficient into
positive and negative parts; feasibility and the finite primal minimum
give equality. The integer price is subadditive. It need not be homogeneous
and is not the same optimization problem.

For Euclidean prices, take any integral lift \(x_0=w+u_0\), with
\(w\in W\) and \(u_0\in U_{\mathbb R}\). Every integral lift is
\(w+u_0+u\), \(u\in U\). Orthogonality gives the exact identity
\[
 p_{\mathbb Z,2}(v)^2
 =\|w\|_2^2+\operatorname{dist}(u_0,U)^2.            \tag{2}
\]
For any full integral basis \(b_i\) of \(U\), successive rounding in
Gram--Schmidt order gives
\[
 p_{\mathbb Z,2}(v)^2
 \le \|w\|_2^2+\frac14\sum_i\|b_i^*\|_2^2,
 \qquad
 p_{\mathbb Z,2}\le p_{\mathbb Z,1}
                 \le\sqrt m\,p_{\mathbb Z,2}.       \tag{3}
\]
A short subset of kernel vectors does not justify (3); their integer span
must be the whole kernel. Conversely a large upper bound from (3) is no
lower bound on the true correction or covering radius.

The appropriate quotient dual is
\[
 \Lambda^*=K^*\cap W,\qquad K^*=\operatorname{proj}_S\mathbb Z^m. \tag{4}
\]
For the second equality, a homomorphism \(K\to\mathbb Z\) extends to
\(\mathbb Z^m\) because \(K\) is a primitive sublattice. For the first,
pairing with \(w\in W\) is unchanged by projection, so integrality on
\(\Lambda\) is exactly integrality on \(K\). This is not the dual of
the zero-image kernel alone. For example, the saturated lattice generated
by \((1,0,H),(0,1,0)\) with image \(x\mapsto x_1\) has zero-kernel
dual minimum one, while its nonzero quotient class has length
\(\sqrt{1+H^2}\).

If the rows of \(R\) lift an integral image basis and the rows of \(B\)
are a full zero-image basis, the intrinsic quotient Gram is
\[
 RR^T-RB^T(BB^T)^{-1}BR^T.                            \tag{5}
\]
Its inverse is the dual Gram in the dual image basis. Formula (5) prices
the real part of (2), not the entire integral fiber.

Finally, let \(g_C=E^T(1,-C,C^2,-C^3,C^4)\) and
\(\Gamma_C=\inf_y\|g_C-A^Ty\|_\infty\). The scalar real problem
with value \(V\) has price \(|V|/\Gamma_C\) when \(\Gamma_C>0\).
This is a lower bound on any complete fiber with that value. It is not
generally equality for that fiber, and it does not rule out proving a
contradictory upper bound from an assumed H1 orbit. A source-independent
selection guard can be useful without being logically compulsory.

## A complete fiber at the original source C=63

At \(n=8,N=14\), the actual orbit starting at 62 has the complete image
\[
 v=(-3,6,0,-6,3),\qquad J(X)=3(X-1)(X+1)^3,
 \qquad J(63)=48758784.
\]
Its exact real 1-price is \(5/729\), and its exact real Euclidean price
squared is \(9/953317\). The minimum integral Euclidean price squared
over the **entire** image fiber is 45. A minimizing integral lift has
coefficient 1-norm 25, so the integral 1-price is between 7 and 25;
no exact integral 1-minimum is claimed.

The [evidence](evidence/_index.md) retains every original coefficient,
the full saturated contact and zero-image kernels, a rational primal/dual
certificate for the real 1-price, and an exhaustive rational closest-vector
check for the integer Euclidean minimum. The latter searches the complete
zero-image lattice, not a selected input line. This is a finite-source
metric separation, with no cofinal conclusion.
