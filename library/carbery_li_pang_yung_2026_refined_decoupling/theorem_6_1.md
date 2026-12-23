---
name: carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1
desc: |
  Theorem 6.1, equation (33), p. 33. Frequency boxes at scale
  R^(-1/n) give square summation in L^p for 2 <= p <= n(n+1)
  with loss R^epsilon.
tags: []
sources: []
created: 2026-12-22T23:11:36Z
updated: 2026-12-22T23:11:36Z
---

# carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1

***

## Theorem 6.1 (Bourgain–Demeter–Guth)

Use §6.1 of the [journal version](./_index.md), pp. 31–34.
Let $c_0>1$ and let $\Gamma:[-1,1]\to\mathbb R^n$ be $C^{n+1}$.
Its derivatives of orders 1 through $n+1$ have supremum norm at
most $c_0n$, and the absolute determinant of the first $n$
derivatives lies in $[1/c_0,c_0]$ throughout. The theorem says
$n\ge1$. The definition on p. 31 starts at $n=2$.

For $R\ge1$ let $Q$ be the least power of two at least $R^{1/n}$.
Take one box for each $s\in Q^{-1}\mathbb Z\cap[-1,1]$,
$$
 \theta_s=\Gamma(s)+
       \sum_{j=1}^n[-Q^{-j},Q^{-j}]\Gamma^{(j)}(s).
$$
For Schwartz functions $f_s$ with Fourier support in $\theta_s$,
each $\epsilon>0$ and $2\le p\le n(n+1)$, equation (33) gives
$$
 \left\|\sum_s f_s\right\|_{L^p(\mathbb R^n)}
 \le C_{n,c_0,\epsilon}R^\epsilon
       \left(\sum_s\|f_s\|_{L^p(\mathbb R^n)}^2\right)^{1/2}.
$$

**Read status: claims checked.** The statement is on p. 33 and
the affine maps defining the boxes are on pp. 31–32. The authors
cite the moment curve theorem of Bourgain, Demeter and Guth
and on p. 34 indicate two ways to obtain uniformity by rescaling,
referring to Lemmas 3.5 and 3.6 of their reference 13. We have
not verified that argument.

## Application

The [[../wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|occupation estimate for odd cycle blocks]]
takes $n=3,4$, $p=n(n+1)$, $R=Q^n$ and
$\Gamma(s)=(s,\ldots,s^{n-1},2^s)$. Its determinant has absolute
value $2^s(\ln 2)^n\prod_{j=1}^{n-1}j!$. This gives a fixed choice
of $c_0$ in each dimension. The proof there passes from the boxes
to moments of a scalar sum, using $p=12$ to bound a denominator
and $p=20$ to rule out the remaining range.
