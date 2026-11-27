---
name: theory/g1_tower/L3462_quotient_contact_price/_proof
desc: Orthogonal defect correction yields the exact norm update; planar area bounds size while cyclic capture forces a separate guard.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3462_quotient_contact_price/_proof

## One contact equation

Use the weighted inner product and the matrices $B_0,H_0,V,H$ of
[[theory/g1_tower/L3461_projective_source_quotient/_proof|the explicit quotient lift]]. Let $J$ be the old real evaluation kernel and
$u(v)$ its orthogonal least-norm preimage of $v$. Regard the added
linear contact $\delta$ as a column of its values on the old source
basis. The residual on the least-norm section and the squared restricted
dual norm are

$$
 r=\delta^tH_0^{-1}VH,\qquad
 s=\delta^tH_0^{-1}\delta-rH^{-1}r^t\ge0.
$$

To see the expression for $s$, split the Riesz representative of
$\delta$ orthogonally into $J$ and its complement. Its full squared
norm is $\delta^tH_0^{-1}\delta$. The complementary part acts as
$r(v)$ on the quotient metric $H$, and therefore has squared norm
$rH^{-1}r^t$.

If $s>0$, let $z\in J$ be the restricted Riesz representative,
so $\delta(z)=\|z\|^2=s$. The least-norm correction satisfying
$\delta(w)=-r(v)$ is $w=-r(v)z/s$, with squared norm $r(v)^2/s$.
It is orthogonal to $u(v)$. The new quotient is therefore

$$
 v^tH_{\rm new}v=v^tHv+\frac{r(v)^2}{s},\qquad
 H_{\rm new}=H+\frac{r^tr}{s}. \tag{1}
$$

Conjugating by $H^{-1/2}$ gives the identity plus a positive rank-one
matrix. Its eigenvalues are 1 and $1+rH^{-1}r^t/s$. Hence

$$
 R:=\frac{\det H_{\rm new}}{\det H}
   =1+\frac{rH^{-1}r^t}{s},\qquad
 \|v\|_H\le\|v\|_{H_{\rm new}}\le\sqrt R\,\|v\|_H. \tag{2}
$$

This bounds the norm change in every direction, not just a product of
successive minima. If $s=0$, the contact vanishes on $J$. If also
$r=0$, it vanishes on the entire old source space. Otherwise the new
image lies in $\ker r$ and has rank at most one; no positive definite
rank-two quotient is claimed in that case.

The exact burst test at $D=80$ reconstructs every full integral kernel
from $L=145$ through 160. The fifteen successive matrices satisfy (1),
and the product of their determinant ratios is strictly less than
$2^{36}$. Thus the cumulative all-direction norm price is less than
18 bits. Each of the first fourteen prices is below two bits; the last
is approximately 10.3271 bits. The rational product bound, rather than
these decimal descriptions, certifies the result. No uniform bound
through arbitrary H1 blocks follows from this finite interval.

## Size and root escape are separate

For an independently warranted source congruence
$\Gamma_e(f)=\{(A,B):A\equiv fB\pmod{2^e}\}$,
the metric area is $2^e\sqrt{\det H}$. A Gauss-reduced basis
$v,w$ has $\|w\|_H\ge\|v\|_H$ and
$|\langle v,w\rangle_H|\le\|v\|_H^2/2$. Consequently

$$
 2^{2e}\det H
   =\|v\|_H^2\|w\|_H^2-\langle v,w\rangle_H^2
   \ge\tfrac34\|v\|_H^4,
$$

or

$$
 \|v\|_H^2\le\frac2{\sqrt3}\,2^e\sqrt{\det H}. \tag{3}
$$

For $m=2D+2$ coefficient coordinates, the explicit rational lift in
L3461 has cost at most $\sqrt m\|v\|_H$. Before any odd-content
improvement, (3) gives the unguarded gain bound

$$
 \frac e2+T-\frac14\log_2\det H
       -\frac12\log_2m-\frac14\log_2(4/3). \tag{4}
$$

The metric in (4) must use the full original-prefix weights. It is a
size bound; it becomes an integer norm certificate only after a nonzero
guard. At the burst cut $(80,153)$ with $T=0$, it exceeds 56 bits.

Here is a sufficient guard with an explicit failed first test. Put

$$
 \beta_0=\frac{3^d(E+3^S)}{2^T}>0,\qquad
 G=\|(-\beta_0,1)\|_H^2.
$$

Assume $h_{01}\le0$. An integer image on a positive integer
original-bank root line has $B\ne0$ and
$A=-\beta B$, where
$\beta=3^d(E+3^SZ)/2^T\ge\beta_0$ for an integer $Z\ge1$.
The squared norm of $(-\beta,1)$ is
$h_{00}\beta^2-2h_{01}\beta+h_{11}$, increasing for
$\beta\ge\beta_0$. Since $|B|\ge1$, every such nonzero row has
squared norm at least $G$. Thus

$$
 3G^2>4\,2^{2e}\det H \tag{5}
$$

makes (3) strictly smaller than every forbidden row and proves root
escape. This is sufficient only. At $(80,153)$ (5) fails, despite the
actual selected rows being guarded; it also fails at every retained
renewal window. Its unsquared logarithmic slack at that cut is about
$-119.89$ bits. This simple cone lower bound cannot certify those
successful finite rows.

Discarding the guard is false. The bounded-digit source of exact value
$-243$ has a guaranteed size margin above seven bits at $(40,73)$,
but its first quotient-metric row vanishes at bank one. Its usable
second row has paid ratio below one. The three cyclic controls in L3461
also retain captured first rows and no false exclusion from usable rows.
For a general quotient metric, no unrestricted first-or-second-row
usable-minimum theorem is claimed: the additional metric hypotheses in
[[theory/g1_tower/L3454_positive_integer_root_minimum/_index|L3454's usable-minimum theorem]] must be checked before applying it.

## The remaining quantified input

A sufficient cofinal supplier would select actual H1 cuts, their complete
original-prefix weights, independently warranted precision $e$, and
root-free integer directions in $\Gamma_e(f)$ such that

$$
 \frac{2^{e+T}\operatorname{odd}(\operatorname{content}(W_v))}
      {\sqrt{2D+2}\sqrt{v^tHv}}\longrightarrow\infty.
$$

Equations (1)-(2) price a fixed-degree contact change and do not create
precision on a fixed direction. Cofinal complete-reset comparisons must
also account for changes in degree, source and original weights. Bounds
on their defect variance and usable directions are unknown here. The
size-only inference is false on controls; the cofinal guarded supplier
itself has neither been proved nor refuted.
