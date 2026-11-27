---
name: theory/models_computation/burst_compression/L11438_integer_span_consumer/_proof
title: Proof of L11438
desc: "Exact argument and limitations for an integer span and rank consumer."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11438

***

Put $t=B/A$ and

$$e_m=A^{-1}\sum_{i\ge0}c_{m+i}t^i,\qquad \Gamma=x_0+e_0.$$

The finite positive alphabet gives $0<e_m\le c_{\max}/(A-B)$.
Direct summation gives $B e_{m+1}-A e_m=-c_m$, hence
$x_m+e_m=\Gamma r^m$ and $0<x_m<\Gamma r^m$.
All these real series concern the same digit word and the same source.

For $Q\in\ker T\cap\mathbb Z^{a+1}$ put
$X_j=\sum_{k=0}^a Q_kx_{j-k}$. Every index is nonnegative because
$b\ge a-1$. The recurrence and the kernel equations give

$$B X_{j+1}=A X_j\quad(b+1\le j\le b+\kappa).$$

Both endpoints are integers. Coprimality therefore gives
$B^\kappa\mid X_{b+1}$. Also
$|X_{b+1}|<\|Q\|_1\Gamma r^{b+1}<B^\kappa$, so $X_{b+1}=0$.
All the next $\kappa$ values vanish as well. This is the only divisibility
versus ordinary size step; it does not apply to arbitrary 2-adic sources.

Let $W$ be the $(\kappa+1)$ by $(a+1)$ matrix with entries $x_{j-k}$
on the range in the statement. A rational spanning family of such $Q$
annihilates every row of $W$. Thus
$\operatorname{rowspace}W\subseteq\operatorname{rowspace}T$. For
$1\le k\le a$, the original recurrence gives the column identity

$$D[:,k]=B W[:,k-1]-A W[:,k].$$

Consequently $\operatorname{rank}D\le\operatorname{rank}W\le
\operatorname{rank}T$. A strict rank increase therefore excludes the
source below the stated size threshold. To exclude an arbitrary fixed
source, the corresponding thresholds must tend to infinity along the
same word; one finite certificate does not suffice.

For a finite signed alphabet the first conclusion and the rank conclusion
remain valid with $\Gamma$ in the size bound replaced by
$C=|\Gamma|+\sup_m|e_m|$, since $|x_m|\le Cr^m$ for $m\ge0$.
No division by a possibly zero $\Gamma$ is needed in this rank proof.

There is also the exact real identity
$X_j+E_j=\Gamma r^jQ(t)$, where $E_j=\sum_kQ_ke_{j-k}$.
Under the positive hypotheses, vanishing of the last $X_j$ gives
$|Q(t)|\le\|Q\|_1e_{\max}t^{b+\kappa+1}/\Gamma$.
At the largest size-admissible anchor this upper threshold is at least
$\|Q\|_1^2e_{\max}A^{-\kappa}$. For a vector of actual degree
$d\ge\kappa$, the elementary lower bound $|Q(t)|\ge A^{-d}$, when
$Q(t)\ne0$, gives no positive exponential margin. This observation does
not rule out useful lower-degree vectors or a stronger arithmetic bound.

The argument is valid for other multipliers. It does not exclude the
signed-three cycles: their constant composite digit word has no rank
increase, and its centered quantity $\Gamma$ is zero. The two checked
positive five-map cycles have composite ratios $25/32$ and $125/128$,
outside the expanding hypotheses. Local linear algebra alone is not a
sign or multiplier discriminator.
