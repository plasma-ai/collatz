---
name: theory/models_computation/sparse_transport/L5189_positive_stopped_boundary_transport/_proof
title: "L5189: Positive stopped occupation and the failed weight restart \u2014 proof"
desc: "The exact shadow family has uniformly bounded positive prefix occupation, but its boundary measure cannot be bounded by a fixed multiple of the original weight."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5189: Positive stopped occupation and the failed weight restart — proof

***

Let $y=T^{67}n$ and $R=n+1$. The exact source formulas give
$6R<y+61<7R$ and, on this shadow family,
$v_2(y+61)=11p+3$. Therefore $2^{11p}<R$.
Since $z+61=(2187/2048)^p(y+61)$,

$$ z+5<7R^\gamma,\qquad \gamma=7\ln3/(11\ln2)<101/100. $$

Also $q\le\log_2(z+5)/3$. Substituting into $h(n)=19+2p+q$
gives the strict upper bound

$$
h(n)<19+\frac{\log_2 7}{3}
 +\left(\frac2{11}+\frac\gamma3\right)\log_2 R
 <20+\frac{13}{25}\log_2 R.
$$

The rational coefficient comparison uses $\gamma<101/100$;
its proof is $3^{700}<2^{1111}$, not rounded floating arithmetic.

Every original in this family has $j=2$, so $a(\pi(n))=4/R^2$.
With the boundary itself excluded, define the positive occupation

$$
P_N=\sum_{n\in F}\frac4{R^2}
 \sum_{0\le t<\min(N,h(n))}\delta_{Q^t\pi(n)}.
$$

Tonelli and $\|f\|_2\le\|f\|_1$ give

$$
\|P_N\|_2\le\|P_N\|_1
 \le\sum_{n\in F}\frac4{R^2}
 \left(20+\frac{13}{25}\log_2R\right)<\infty.
$$

This inequality includes every repeated state and every unequal-time
merger. Enlarge to all integer $R\ge N_0+1$ and integrate the
positive decreasing summand to get the stated explicit bound

$$ \frac4{N_0}\left[20+\frac{13(\ln N_0+1)}{25\ln2}\right]. $$

The same estimate constructs $P_\infty$ in $\ell^1$.
Let $b_0$ be the boundary pushforward of $a$ restricted to $F$.
Splitting each orbit at its actual $h(n)$ yields, as nonnegative
possibly infinite sums,

$$ W_F=P_\infty+\sum_{t\ge0}L^t b_0. $$

For finite occupation horizons the delayed tail is bounded above by
$\sum_{t<N}L^t b_0$. The reduction does not bound that expression.

For $r=1$, the canonical boundary has $j=1$, so
$a(\pi(X))=2/(X+1)^2$. Injectivity from L5188 gives
$b_0(\pi(X))=4/R^2$. On fixed $p=1$ and arbitrary $q$,
$z+5>6R$ and $X+1=(9/8)^q(z+5)-4$. Since $R\ge N_0+1$,

$$
\frac{b_0(\pi(X))}{a(\pi(X))}
 =2\left(\frac{X+1}{R}\right)^2
 >50(9/8)^{2q}.
$$

L5188 realizes every such $q$ by actual positive originals. Thus the
proposed pointwise restart $b_0\le Ca$ fails for every finite $C$.
Another source-dependent weight or a direct norm estimate for $b_0$
is not excluded. An injective boundary map alone does not imply a
sublinear occupation bound: a positive atom on an infinite ray has
energy exactly proportional to its length.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
