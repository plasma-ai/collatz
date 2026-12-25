---
name: theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time/_proof
desc: |
  Compare the time after landing with a truncated moment on
  the heads. Summation by parts recovers the signed test.
tags: []
sources: []
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time/_proof

***

For [[theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time/_index|L15028]]
write $U(X)=\sum_{z\le X}t(z)^p/z$ over visiting heads.
The truncated time moment $M(N)=1+\sum a_z\min(t(z),N)^p$
on these heads is at most $O(1+U(N^A))$ for sufficiently
large fixed $A$: the reciprocal tail has a power saving by
`label_facts` in the article. Conversely if $M(N)=O((\ln N)^r)$,
take $N=\lceil X^{2/p}\rceil$. A term with $z\le X$ and $t(z)\ge N$
would cost at least a constant times $X$. Thus $U(X)\ll M(N)$
at this cutoff.

Put $D(j)=\sum_{n=1}^j n^p\Delta_n$. By L15027 the differences
are summable, so $D(j)=o(j^p)$. With $c=\lim H_n$, summation
by parts gives
$$
 \sum_{n=1}^N(n^p-(n-1)^p)(c-H_n)
   =N^p\sum_{j\ge N}(j^{-p}-(j+1)^{-p})D(j).
$$
The sum of weights on $[2^iN,2^{i+1}N)$ is at most $2^{-ip}$.
The one-sided bound therefore transfers to the left. The
truncated comparison of L15027 bounds $M(N)$ by this sum up
to constant factors and an additive constant. It also bounds
the absolute weighted differences by $O(M(N))$. This proves
equivalence for little-oh and the analogous upper bounds.

Let $h$ be the landing time and $v=\log_2 X$. For a fixed
label $z$, group strict rows of length $l$ and odd count $g$
by $i=\lfloor l-\theta g\rfloor$, $\theta=\log_2 3$.
Strictness gives $i\le l\le16(i+1)$, at most two counts per
length and $2g-l=2(\gamma l-i)/\theta+O(1)$ with
$\gamma=1-\theta/2$. By the point estimate in the proof of
L15027 the reciprocal mass in group $i$, weighted by
$1+|l-i/\gamma|^p/(1+i)^{p/2}$, is $O_p(1/z)$.
For $b=\log_2(X/z)$ the size formula gives $i\le b+O(1)$ and
$x/X\ll2^{i-b}$. Sum over $i$ against this geometric bound,
then over labels, using summability of $(1+(\ln z)^p)/z$
there. This gives $\mathbb E|h-v/\gamma|^p\ll_p v^{p/2}$
for all $p>0$.

The remaining time $t(\Lambda(x))$ on visitors has moment
between constant multiples of $U(X)$ and $1+U(2X)$. For the
lower bound use `landing_law_lower_bound` at each head through
$X$. For the upper bound use `landing_finite_count` and assign
the labels divisible by three as in L15027, summing against
$(1+r+t(w))^p$. Thus the mean criterion follows by addition.
In standard units the remaining time tends to zero in
probability by tightness of visiting labels. By L14131 and
the bound at all orders the normalized landing times have
convergent absolute moments. The absolute moments of order $p$ of
the normalized full times converge to $\mathbb E|G|^p$ for
standard normal $G$ exactly when the normalized
remaining time tends to zero in $p$-th mean. Necessity follows
from uniform integrability of both normalized $p$-th powers,
sufficiency from the triangle inequality or subadditivity.
Boundedness follows by the same two inequalities.
