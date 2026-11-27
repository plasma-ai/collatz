---
name: theory/g1_tower/L3213_source_conditioned_contact_metric/_proof
desc: Orthogonal projection gives the joint correction, and triangular elimination gives its positive innovation sum.
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# theory/g1_tower/L3213_source_conditioned_contact_metric/_proof

***

Write $H_0=(E^tG^{-1}E)^{-1}$. The unique least-cost vector of image $z$
is $c_0=G^{-1}EH_0z$. Every other vector with this image is $c_0+k$,
where $E^tk=0$. Since $c_0^tGk=z^tH_0E^tk=0$, its squared cost is

$$
z^tH_0z+k^tGk.
$$

The positive semidefinite matrix

$$
K=G^{-1}-G^{-1}EH_0E^tG^{-1}
$$

is the inverse-metric projection onto the evaluation kernel: $E^tK=0$,
$KGK=K$, and $KGk=k$ when $E^tk=0$. The new contacts require
$\Delta^tk=-Rz$, where $R=\Delta^tG^{-1}EH_0$. Their covariance is
$S=\Delta^tK\Delta$. Independence of the contact functionals restricted
to the kernel says precisely that $S$ is positive definite.

The vector $k_*=-K\Delta S^{-1}Rz$ satisfies both constraints and has
cost $z^tR^tS^{-1}Rz$. Any other allowed $k$ differs from $k_*$ by
a vector in the contact kernel. Their metric cross term vanishes, so this
is the minimum. This proves

$$
H=H_0+R^tS^{-1}R.
$$

For the operator comparison, conjugate $Y^tHY$ by
$G_{\rm old}^{-1/2}$. Its two positive eigenvalues have maximum $C_2^2$
and sum $\tau$, giving $C_2^2\le\tau\le2C_2^2$.
The decomposition has the exact positive trace form

$$
\tau=\operatorname{tr}(G_{\rm old}^{-1}Y^tH_0Y)
+\operatorname{tr}(G_{\rm old}^{-1}(RY)^tS^{-1}RY).
$$

Successively eliminating a positive definite symmetric matrix gives
$S=L\operatorname{diag}(d_i)L^t$, with $L$ unit lower triangular and
each $d_i>0$. Put $Z=L^{-1}RY$. Substitution in the last trace gives

$$
\tau_c=\sum_i\frac{Z_iG_{\rm old}^{-1}Z_i^t}{d_i}.
$$

Thus each term includes the residual after earlier contacts have been
eliminated. Neither $Z_i$ nor $d_i$ is its unconditioned counterpart.
For no contacts the correction is the empty sum.

Finally let $W$ be the matrix of the least-quadratic coefficient lift,
so $W^tW=H$. For an old norm $g$ with
$g(w)^2\ge w^tG_{\rm old}w$, Cauchy--Schwarz gives

$$
\|WYw\|_1^2\le p\|WYw\|_2^2
\le p\tau\,w^tG_{\rm old}w\le p\tau g(w)^2.
$$

All these statements are exact. There is no replacement of the original
source by an unrelated vector and no bound on the size of the trace.
