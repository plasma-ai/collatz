---
name: theory/g1_tower/L3505_local_gaussian_window/_proof
title: Local Gaussian windows with literal source cost — proof
desc: Gaussian cancellation, a unique least dyadic term and a coefficientwise norm bound give the integer exclusion.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# Local Gaussian windows with literal source cost — proof

Write $c_0=1$ and $c_j=2^{G_{j-1}}(2^{g_{j-1}}-1)$ for $j>0$.
In $Af$ group $a_kc_jx^{S_j}$ by $n=j+k$. The groups through $r$
give precisely $B$. For $r<n\le r+m$, all relevant $j=n-k$ lie in
the prescribed segment, and

$$
S_{n-k}=S_n-kd_r-ck(n-r)+\frac{ck(k+1)}2,
\qquad c_{n-k}=2^{-gk}c_n.
$$

Thus the group divided by $c_nx^{S_n}$ is

$$
\sum_{k=0}^m(-1)^k{m\brack k}_{x^c}
 (x^c)^{k(k-1)/2}(x^{c(r-n+1)})^k
=\prod_{i=0}^{m-1}(1-x^{c(r-n+1+i)})=0.
$$

The Gaussian polynomial has nonnegative integer coefficients, constant
coefficient one, degree $ck(m-k)$ and coefficient sum $\binom mk$.
These facts and the displayed identity follow by induction from its
recurrence ${m\brack k}_z={m-1\brack k-1}_z+z^k{m-1\brack k}_z$.

At $n=r+m+1$, the term $k=m$ has a unique monomial of least
valuation: its $x$ degree is $md_r+S_{r+1}=S_r+(m+1)d_r$ and its
coefficient has valuation $G_r+gm$. For $k<m$, the minimum degree
exceeds this by $c(m+1-k)(m-k)/2$; the minimum coefficient valuation
is again $G_r+gm$. For later groups with $j\le r+m+1$, increasing
$n$ strictly increases the minimum degree. For $j>r+m+1$, both
$S_j>S_{r+m+1}$ and $G_{j-1}\ge G_r+gm$ hold, and multiplication
by an $a_k$ cannot lower either quantity. Hence the first surviving
monomial alone has least valuation $T$. Evaluation at $2/p$ preserves
the valuation of a monomial for odd $p$, proving exactness. The degree
bound for $B$ follows by maximizing over its $m+1$ summands; it also
bounds $A$.

For $q=2/3$, put $|P|_q=\sum_i|P_i|q^i$. Then

$$
\sum_{k=1}^m|a_k|_q\le
\sum_{k=1}^m\binom mk(2^gq^{d_r})^k=\delta.
$$

All truncations of $f$ have nonnegative coefficients and are bounded
at $q$ by $F_r$. Therefore $|A|_q\le1+\delta$ and
$|B|_q\le(1+\delta)F_r$. Multiplying by $3^L$ proves the literal
norm bounds. Moreover $|A(q)-1|\le\delta$ and
$|B(q)-F_r|\le\delta F_r$, giving both signs when $\delta<1$.

If $f(q)=-x_0$ in $\mathbb Q_2$, the ordinary integer
$C=-3^L(x_0A(q)+B(q))$ is nonzero by those real signs and satisfies
$v_2(C)=T$. Its absolute value is at most
$3^L(1+\delta)(x_0+F_r)$, which gives the claimed inequality.
Finally $A$ has constant coefficient one and every other term evaluates
to an even dyadic integer. Thus $3^LA(q)$ is odd, as is its gcd with
$3^LB(q)$. Removing the full gcd cannot cost dyadic precision.

The right endpoint is essential. For blocks $(2,1),(3,1),(2,1)$
followed by long positive runs, take $r=m=c=g=1$. The proposed
polynomials are $A=1-2x^3$, $B=1+x^2-2x^3$. Their residual has
order $9$, whereas dropping the right-endpoint condition would predict
$10$. This is a counterexample only to the weakened hypothesis.
