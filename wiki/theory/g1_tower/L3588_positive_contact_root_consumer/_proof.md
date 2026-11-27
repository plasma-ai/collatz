---
name: theory/g1_tower/L3588_positive_contact_root_consumer/_proof
desc: Exact finite evaluation, positive roots, and odd-denominator approximation prove the residual-fibre consumer without an infinite-source estimate.
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# theory/g1_tower/L3588_positive_contact_root_consumer/_proof

Write $q_0=2/3$. The factor $3q-2$ vanishes at $q_0$, so

$$
\frac{3^n}{g}H(q_0)=\alpha f(q_0)-\beta.
$$

Triangle inequality gives the first bound, and $H_k=0$ for $k<N$
gives the second:

$$
|\alpha f(q_0)-\beta|
\leq \frac{3^n}{g}\sum_k |H_k|q_0^k
\leq \frac{3^n}{g}q_0^N\|H\|_1.
\tag{1}
$$

If $\alpha Y+\beta=0$ for a positive integer $Y$, then $\alpha\ne0$
because the image is nonzero. Since $f(q_0)\geq0$,

$$
|\alpha f(q_0)-\beta|
=|\alpha|(f(q_0)+Y)
\geq |\alpha|(f(q_0)+1)\geq1.
\tag{2}
$$

This proves the root tests. The crude radius can replace the weighted
one in every sufficient test. Before dividing the full content, (2)
also gives $Y\leq2^N\|H\|_1/3^{N-n}$.

The degree assumptions ensure $a,b$ are ordinary integers. The contact
assumption gives $v_2(H(q_0))\geq N$, because all denominators are odd.
If $f(q_0)+Y$ is divisible by $2^N$ in the dyadic field, then

$$
aY+b=3^n\bigl(P(q_0)(Y+f(q_0))-H(q_0)\bigr)
$$

is divisible by $2^N$. Here $P(q_0)$ has nonnegative dyadic valuation.
After dividing $g$, the nonzero ordinary integer $\alpha Y+\beta$
has valuation at least $t=N-v_2(g)$. Thus

$$
2^t\leq |\alpha Y+\beta|
\leq Y(|\alpha|+|\beta|).
\tag{3}
$$

When $t<0$, the first inequality follows simply from nonzero ordinary
integrality. Dividing an odd part of $g$ loses no dyadic precision;
dividing its power of two loses exactly the stated amount in this
guarantee.

For the fibre assertion, fix finite coefficient-degree bounds and all
rational contact equations. Let $K_{\mathbb Q}$ be their rational
kernel, $K_{\mathbb R}$ its real extension, and $\pi$ the rational
evaluation map. Take an integral section $s$ with $\pi(s)=(a,b)$.
Every $v\in s+\ker\pi$ has the same signed value

$$
\frac{3^n}{g}H(v)(q_0)=\alpha f(q_0)-\beta.
$$

Equation (1) therefore bounds every normalized residual norm on this
entire real fibre. If its left side is at least one, no correction
inside that fibre can establish the unit-radius condition. No assertion
of numerical optimality is involved.

Choose integral vectors $z_1,\ldots,z_k$ spanning $\ker\pi$ over the
reals by clearing denominators in a rational basis. Given
$v=s+\sum_i\lambda_i z_i$, let positive odd integers $d$ tend to
infinity and choose integers $m_i$ nearest $d\lambda_i$. The integral
sections

$$
S_d=ds+\sum_i m_i z_i
$$

satisfy $\pi(S_d)=d(a,b)$ and $S_d/d\to v$. Their complete image
content is $dg$, with $v_2(dg)=v_2(g)$, and their primitive pair is
$(\alpha,\beta)$. Linearity and continuity in this finite-dimensional
space give

$$
\frac{H(S_d)}{dg}\longrightarrow\frac{H(v)}{g}
$$

in both residual norms. A strict root-exclusion inequality in the real
fibre consequently survives some integral reconstruction. The dyadic
gain in (3) stays exactly unchanged, so this operation cannot improve
the gain of that fixed evaluated direction. It need not attain an
optimal integral lift or preserve a small raw coefficient norm.
