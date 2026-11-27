---
name: theory/models_computation/burst_compression/L11437_paid_real_selector_counterexamples/_proof
title: Proof of L11437
desc: The complete argument, its exact finite inputs where needed, and its scope.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: '2026-10-29T11:17:03Z'
---

# Proof of L11437

***

Let $\epsilon_j$ be the parity of the binary digit sum of $j$,
$C_j=\sum_{a<j}\epsilon_a$, and

$$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j,\qquad
q=8/9,\quad z=128/243.$$

The real value is well defined. Uniformly in every binary word,

$$\frac{23}{16}<1+qz\le F_{\mathbb R}(z)<\frac{31}{16}.$$

For the upper bound replace every $C_j$ by zero, sum the terms through
$j=23$, and bound the rest by
$q^{\binom{24}{2}}z^{24}/(1-q^{24}z)$. The two endpoint comparisons
are exact rational inequalities and are replayed by the evidence.

The exact inputs are `cancellation_tm_12.json` and
`cancellation_tm_12_target_5_4.json` in the shared evidence assets. Each
stores the original word bits and 25 integer coordinates, not a cached
success result. They were obtained by continued-fraction combinations
of two integral kernel vectors; verification needs neither that search
nor a lattice basis. It reconstructs the original equations

$$\sum_{k=0}^{24}r_k q^{kM+\binom{M+i-k}{2}+C_{M+i-k}}=0
\quad(1\le i\le12)$$

after exact common-denominator clearing, and checks
$0<H(r)\le9^{145}2^{2304}$. With $z'=q^Mz$ it then reconstructs

$$Q=\sum_k r_k(z')^k,\qquad
P=\sum_k r_k(z')^k\sum_{j=0}^{M-k}q^{\binom j2+C_j}z^j.$$

For both inputs $Q\ne0$ and

$$\max\{1+qz-P/Q,\ P/Q-31/16\}>1/16.$$

This proves the strict real-selector failure, not just failure of a
sufficient tail estimate. The first rational slope is greater than
$2^{299}$. The second lies strictly between one and two, proving the
claimed separation of finite predicates.

For each input the exact signs of $\sum_k r_k X^k$ differ at
$X=3z'/4$ and $5z'/4$. The intermediate value theorem gives a root of
$Q_r(X)$ between $3z/4$ and $5z/4$. At prime seven the reduced
denominator retains its degree 19 and is coprime to the reduced
numerator. Since all coefficient denominators are powers of three,
degree-preserving coprime reduction proves coprimality over $\mathbb Q$.
The root is therefore a genuine pole of $P_r/Q_r$.

For comparison, the real selector is
$|Q_r(z)|>16|Q_r(z)F_{\mathbb R}(z)-P_r(z)|$.
The uniform interval for $F_{\mathbb R}$ shows that it implies
$1<P_r(z)/Q_r(z)<2$. The second input proves that the converse fails.
This is strictness of finite predicates, not of their cofinal quantified
versions. The counterexamples refute the universal all-paid-vector
estimate and a zero-free disk of radius $z/4$ centered at $z$ for the
whole paid family at this window. They do not refute the existence of
a good paid vector, a special reduced basis, or a cofinal selector.
