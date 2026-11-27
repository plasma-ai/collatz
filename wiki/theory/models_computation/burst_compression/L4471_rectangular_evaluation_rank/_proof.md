---
name: theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_proof
title: "A Newton zero-block bound and the evaluation rank"
desc: "Exact two-adic slopes bound zero blocks of polynomial multiples and force the rectangular image to have dimension two."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-27T23:16:45Z
---

# A Newton zero-block bound and the evaluation rank

***

Use $a_j$, $F$, $M=8n$, and $d=2n$ from the [statement](_index.md).

## The zero-block lemma

The exact coefficient valuations and their successive differences are

$$v_2(a_j)=3\left(\binom j2+C_j\right),\qquad
v_2(a_{j+1})-v_2(a_j)=3(j+\epsilon_j).$$

These differences are nondecreasing. Equal consecutive differences occur
exactly at a transition $(\epsilon_j,\epsilon_{j+1})=(1,0)$, and no value
occurs more than twice. Thus every face of the lower Newton polygon of
$F$ has horizontal length at most two.

For completeness, the product fact needed here follows directly from
valuations. At a fixed real supporting slope $\lambda$, minimize
$v_2(c_j)-\lambda j$ over the nonzero coefficients of a series. For $F$
these minima occur at a nonempty finite set, since its valuations grow
quadratically. The same is true for a nonzero polynomial $U$. In $UF$, the
minimum weighted valuation is the sum of the two minima. At the smallest
sum of minimizing indices the pair of indices is unique, so the coefficient
cannot cancel; the same holds at the largest sum. Consequently the smallest
and largest minimizing indices of the product are the sums of the
corresponding extreme indices of the two factors. Every face length of the
product is therefore the sum of their face lengths at that slope.

If $\deg U\le h$, each face of $UF$ has horizontal length at most $h+2$.
As the slope increases, minimizing indices of $F$ tend to infinity, so the
product has infinitely many nonzero coefficients and its lower polygon
continues indefinitely. A block of $s$ consecutive zero coefficients beyond
the first nonzero coefficient forces a polygon face to bridge the block,
with horizontal length at least $s+1$. Hence $s\le h+1$. In particular,
no nonzero $U$ of degree at most $h$ can give $h+2$ consecutive zeros there.

This allows flat faces of length two and does not assert total positivity,
strict convexity, or nonvanishing of every square minor.

## Full row rank

Make the invertible rational coordinate change $c_k=r_kq^{kM}$. The local
equations become

$$\sum_{k=0}^d c_ka_{M+i-k}=0,\qquad 1\le i\le n.$$

If these rows had a nonzero relation $(\gamma_1,\ldots,\gamma_n)$, the
polynomial $U(X)=\sum_{j=0}^{n-1}\gamma_{n-j}X^j$ would satisfy

$$[X^{M+n-k}]UF=0,\qquad 0\le k\le d.$$

This is a block of $2n+1$ zeros beyond the first nonzero coefficient
(whose index is at most $n-1$, because $a_0=1$). The zero-block lemma,
with $h=n-1$, excludes it. The row rank is $n$, so the kernel has dimension
$(2n+1)-n=n+1$.

## Independence of the two evaluation functionals

Let $S_j=\sum_{\ell=0}^j a_\ell z^\ell$. Suppose first that the functional
$P(z)-wQ(z)$ vanishes on $K$, with $w\in\mathbb Q$. The annihilator of
$K$ is the row space of the local equations. Therefore some rational
$\gamma_1,\ldots,\gamma_n$ satisfy

$$z^k(S_{M-k}-w)=\sum_{i=1}^n\gamma_i a_{M+i-k},
\qquad 0\le k\le d.$$

For $1\le k\le d$, subtract $z$ times the equation at $k-1$. The left
side is $-z^{M+1}a_{M+1-k}$. Thus

$$\sum_{i=1}^{n+1}\beta_i a_{M+i-k}=0,\qquad 1\le k\le d,$$

where

$$\beta_1=\gamma_1+z^{M+1},\qquad
\beta_i=\gamma_i-z\gamma_{i-1}\ (2\le i\le n),\qquad
\beta_{n+1}=-z\gamma_n.$$

The vector $\beta$ is nonzero: back substitution from its last coordinate
would otherwise give all $\gamma_i=0$ and then $z^{M+1}=0$. Reversing
$\beta$ gives a polynomial of degree at most $n$ whose product with $F$
has $2n$ consecutive zero coefficients, at indices $M-n+1$ through
$M+n$. For $n\ge2$ this contradicts the zero-block lemma, because
$2n\ge n+2$ and the block is beyond index $n$.

It remains to exclude the possibility that $Q(z)$ alone vanishes on $K$.
Its coefficient row is $z^k$, so the same row-space representation and
subtraction apply with zero left side after subtraction. Now
$\beta_1=\gamma_1$, with the same other coordinates. The representing
$\gamma$ is nonzero, since $z^k$ is a nonzero row. Back substitution again
shows $\beta\ne0$, and produces the same forbidden zero block.

Every nontrivial rational relation between $P(z)$ and $Q(z)$ is one of
these two cases after scaling. Their restrictions to $K$ are therefore
linearly independent for $n\ge2$.

## Scope and controls

This is a statement about the full rational kernel. It places no bound on
the size of an integral vector outside a specified evaluation line. That
quantitative requirement remains the
[[theory/models_computation/burst_compression/L4473_binary_ramp_short_spanning_supplier/_index|open short-spanning supplier]].

At $n=1$, with all bits outside the local block zero, the local words
$010$ and $110$ have rank-one evaluation images. The retained exact
enumeration checks these two boundary cases and all $64$ local words at
$n=2$. The theorem for $n\ge2$ is the argument above, not an extrapolation
of the enumeration.

For $q=8/25$ the exact two-adic coefficient slopes are unchanged, so this
proof applies to multiplier five as well. Sign reflection also leaves it
unchanged. The multiplier-three distinction occurs in the
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|paid height estimate]], not in this rank theorem.
