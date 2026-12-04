---
name: theory/spine_potential/L10504_ge_normal_tail_cone/_proof
title: "Normal Hankel blocks force eventual positive-tail forms: proof"
desc: "Finite convex separation gives tail-positive integer forms at each normal block, with general degree and height bounds that do not pay for GE exclusion."
tags: []
sources: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:06:14Z
---

# Normal Hankel blocks force eventual positive-tail forms: proof

***

**Standing.** Complete author-recorded argument; no independent review.

Let $H$ send a polynomial of degree at most $d$ to its $s$ residuals.
The cone of polynomials with nonnegative $\beta$-tails is generated
by $X^i$ for $0\le i\le d$ and $(bX-a)X^i$ for $0\le i<d$.
Indeed the polynomial tail identity of
[[theory/spine_potential/L10503_ge_positive_tail_forms/_index|L10503]]
writes each member using the constant generator and the latter
generators with nonnegative coefficients. Conversely every listed
generator has nonnegative tails.

Take the convex hull of the finitely many residual columns of these
generators. If it contains zero, a convex combination gives a fitting
polynomial. A nonzero nonnegative generator combination cannot be the
zero polynomial: evaluation at $\beta$ first forces all coefficients
of the state generators to vanish, and then $(bX-a)Q=0$ forces $Q=0$.
If the convex hull does not contain zero, its point nearest zero has
strictly positive inner product with every residual column. Thus
there are weights $u_0,\ldots,u_{s-1}$ with

$$f_i=\sum_{j<s}u_jw_{i+j}>0\quad(0\le i\le d),\qquad
bf_{i+1}-af_i>0\quad(0\le i<d).$$

These are the exact alternatives: a fitting cone vector or a strictly
positive, strictly geometrically increasing sliding potential.

In the second case $u=B^{-1}(f_0,\ldots,f_{s-1})^t$. Since
$0<f_0<\cdots<f_{s-1}$,

$$\|u\|_1\le s\|B^{-1}\|_\infty f_{s-1}=M f_{s-1}.$$

On the other hand $f_d\le\|u\|_1$ because the word is binary, whereas
$f_d>\beta^{d-s+1}f_{s-1}$. The assumed bound contradicts these
inequalities. Thus a cone vector exists.

Its nonnegative generator coefficients may be chosen rational. One
elementary justification is to choose a positive dependency of
minimal support: its columns form a circuit and its kernel has
dimension one, since a second kernel vector would let a coefficient
reach zero while retaining a nonnegative dependency. A rational
matrix with a one-dimensional kernel has a rational generator.
Clear denominators to obtain the stated integer polynomial.

For the quantitative statements, each cofactor of the binary
$s$-square matrix has magnitude at most
$(s-1)^{(s-1)/2}$ by Hadamard. The adjugate formula and two row-sum
factors of $s$ give the claimed bound for $M$. At $\beta=3/2$,
each residual column of a generator has entries of magnitude at most
3. A minimal positive dependency uses at most $s+1$ columns.
Choose its independent rows; its primitive signed cofactor vector
has entries at most $(3\sqrt{s})^s$. Each polynomial generator has
coefficient norm at most 5. Summing gives

$$\|P\|_1\le5(s+1)(3\sqrt{s})^s.$$

These bounds give degree $O(s\log s)$ and coefficient cost
$O(s\log s)$ in bits. They do not imply the degree-$2s$, height-$32^s$
supplier of
[[theory/spine_potential/L10503_ge_positive_tail_forms/_index|the positive-tail consumer]].
Larger precision is accompanied by a potentially larger bill.
The normal blocks supplied by
[[theory/spine_potential/L10501_binary_normal_hankel_indices/_index|L10501]]
therefore remove qualitative existence, not quantitative cost.

A concrete degree obstruction is $s=6,d=7$, word $1001101000001$,
and

$$u=(53304,24865,-40211,-71276,18972,113393).$$

It gives
$$f=(1000,1906,3626,6893,13093,24865,53304,113393),$$
all positive, with $\min_i(128f_{i+1}-243f_i)=905$.
The leading determinant is 1 and the windows are distinct, yet even
the full $\rho$-tail cone is empty at this degree. This is below
$2s$ and does not refute degree $2s$. The
[[theory/spine_potential/L10505_ge_tail_inverse_bound/_index|refuted inverse sharpening]]
likewise defeats a specific relaxed estimate rather than that
useful-degree cone statement.
