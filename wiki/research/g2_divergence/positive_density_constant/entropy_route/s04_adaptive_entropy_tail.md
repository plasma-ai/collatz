---
name: research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail
desc: |
  Choosing the ternary precision from the actual binary total gives
  J_(12m) <= J_m ((log m + 16)/(2 a_0 m) + exp(-5m/256)) and the tail
  E(m) <= 2^128 m^-6, with 1760 exact comparisons.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 4: Adaptive precision and an explicit entropy tail.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

**Theorem 4.1.** For every integer $m\ge1$,

$$
\boxed{J_{12m}\le J_m\left(
\frac{\log m+16}{2a_0m}+e^{-5m/256}\right),
\qquad a_0=\tfrac43\log2.}
\tag{6}
$$

In particular,

$$
\boxed{E(m)\le2^{128}m^{-6}\qquad(m\ge1).}
\tag{7}
$$

*Proof.* Fix a prefix length $r$, and write $W=(g_1,\ldots,g_r)$, $L=L_r$,
$Y=Y_r$, $B=2^LY$. The odd integer $B$, together with $r,L$, determines the
word: for $r>1$, $B-3^{r-1}=2^{g_r}B'$ with $B'$ odd, so its binary valuation
recovers $g_r$. Repeat and recover $g_1$ from the total.

Choose the ternary precision from the actual binary total:

$$
N(L)=\left\lceil L\log_3 2\right\rceil,\qquad Z=Y\bmod3^{N(L)},\qquad
Q=\left\lfloor B/3^{N(L)}\right\rfloor.
$$

Given $(L,Z,Q)$, recover $B$ and then $W$. Since $3^{N(L)}\ge2^L$,
$0\le Q\le Y$. Gibbs' inequality against the distribution proportional to
$e^{-\sqrt q/2}$, $q=0,1,\ldots$, whose normalizing sum is at most
$1+\int_0^\infty e^{-\sqrt x/2}\,dx=9$, gives

$$
\operatorname{H}(W\mid L,Z)\le\operatorname{H}(Q)
\le2\log3+\tfrac12\mathbb E\sqrt Q<2\log3+13/10.
\tag{8}
$$

This is the key change: words with large binary totals are not discarded; the
unobserved part is represented by a small-entropy quotient.

The total has variance $2r$. If $U$ is an independent uniform variable on
$[-1/2,1/2]$, disjoint unit intervals give $h(L+U)=\operatorname{H}(L)$.
Gaussian maximal differential entropy, equivalently nonnegativity of relative
entropy to the Gaussian with matching mean and variance, yields

$$
\operatorname{H}(L)\le\tfrac12\log(2\pi e(2r+1/12))\le\tfrac12\log(40r).
\tag{9}
$$

For $h\ge1$ put $q_h=\mathbb P(N\ge h)$. Let $e_h^*$ be the average entropy of
digit $h$ conditional on earlier digits and on $L$, retaining only totals with
$N(L)\ge h$, without renormalizing their probabilities. The entropy chain rule
gives $\operatorname{H}(Z\mid L)=\sum_he_h^*$. Since
$\operatorname{H}(W)=2r\log2$, decoding and $N\log3<L\log2+\log3$ imply

$$
\begin{aligned}
\sum_{h\ge1}(q_h\log3-e_h^*)
&=\mathbb EN\log3-\operatorname{H}(Z\mid L)\\
&\le\operatorname{H}(L)+\log3+\operatorname{H}(Q)\\
&\le\tfrac12\log(40r)+3\log3+13/10.
\end{aligned}
\tag{10}
$$

Every summand on the left is nonnegative.

Apply (2) to the retained conditional digit laws. The omitted totals have
$k_{l,h}\le1$, so

$$
q_h\log3-e_h^*\ge
a_0\bigl(\bar k_{r,h}-(1-q_h)\bigr).
$$

If $J_{h-r}>0$, (3) bounds this below by $a_0(J_h/J_{h-r}-\mathbb P(N<h))$. If a
denominator vanishes, monotonicity makes the desired recurrence immediate.

Set $r=10m$, and sum over $h=11m+1,\ldots,12m$. Monotonicity gives
$J_h/J_{h-r}\ge J_{12m}/J_m$. In this range $N<h$ implies $L<1.91r$, because
$3^{120}<2^{191}$. The elementary Chernoff bound for the geometric sum gives

$$
\mathbb P(L<1.91r)\le e^{-r/512}=e^{-5m/256}.
$$

For example its exact rate is $\frac{191}{100}\log(182/191)-\log(91/100)>1/512$;
the certificate checks this using rational logarithm bounds. At $r=10m$ the
right side of (10) is at most $\frac12\log m+8$, since $\log540+13/10<8$. This
proves (6).

Write its factor as $F_0(m)$. It decreases for $m\ge1$. Starting with $J_h\le2$,
the exact certificate covers intervals

$$
[a12^i,(a+5)12^i),\quad a=100,105,\ldots,1195,
\quad i=0,\ldots,7.
$$

At the left endpoint it starts from $2\min(1,F_0(\lfloor a/12\rfloor))$ and
multiplies by $\min(1,F_0(a12^u))$ at each subsequent scale. All 1760 rational
comparisons give $J_h\le6\cdot2^{128}h^{-7}$. The trivial bound handles $h<100$;
all later scales follow because $12^7(1+1/m)^7F_0(m)<1$ for every $m\ge100\cdot12^7$; both factors decrease in $m$. The largest checked
ratio to the claimed coefficient is less than $0.856833$, at $(a,i)=(100,7)$.
Finally

$$
E(m)=\sum_{h\ge m+1}J_h
\le6\cdot2^{128}\int_m^\infty x^{-7}\,dx=2^{128}m^{-6}.
$$

$\square$

The finite comparisons use the positive atanh series for logarithms, with an
explicit rational remainder, and positive Taylor polynomials for $e^x$ to
upper-bound $e^{-x}$. Floating-point numbers are printed only as diagnostics,
never used as acceptance tests. The next section gives the stronger bound used
in the final construction.
