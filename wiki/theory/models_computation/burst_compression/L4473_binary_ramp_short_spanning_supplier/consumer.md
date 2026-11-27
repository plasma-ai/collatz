---
name: theory/models_computation/burst_compression/L4473_binary_ramp_short_spanning_supplier/consumer
title: "The conditional integer-exclusion consumer"
desc: "The proposed spanning bound pays every coefficient and denominator and would contradict rank two for a fixed integer source."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-27T23:16:45Z
---

# The conditional integer-exclusion consumer

***

This is a proved implication conditional on the open [supplier](_index.md).
It does not assert that the supplier holds.

Fix one binary word. Use $F,q,z,M,d,E,V$ from
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470, which supplies the full height and precision bounds for every local kernel vector]].
If $\|r\|_\infty\le3^{4n^2+4n}$, those bounds give

$$\begin{aligned}
V-\log_2(5\,3^{E+4n^2+4n})
={}&(120-72\log_2 3)n^2+(75-50\log_2 3)n+7-\log_2 5\\
>&3n^2.
\end{aligned}$$

Indeed $3^{41}<2^{65}$ and $5<8$. After subtracting $3n^2$, these
comparisons give the lower bound $(117n^2-175n)/41+4$, positive at $n=1$
and increasing for integral $n\ge1$.

Suppose now that $F(z)=w$ in $\mathbb Q_2$ for one fixed ordinary integer
$w$. Choose a supplied order with $3n^2>\log_2(|w|+1)$. For every vector
in its spanning family, $N=Bw-A$ is an ordinary integer with

$$v_2(N)\ge V,\qquad
|N|\le(|w|+1)5\,3^{E+4n^2+4n}<2^V.$$

Thus $N=0$. The entire rational span maps into the line $A=wB$. This
contradicts
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471, which gives rank-two evaluation of the full kernel for every n at least two]].
The supplier would therefore exclude *every* ordinary integer value of this
binary-ramp series, not just positive ones. No assumption about the evaluation
of an individual basis vector is needed, and the family need only span over
$\mathbb Q$; it need not be a saturated lattice basis.

More generally, the same implication holds if the supplied family has maximum
norm $R_n$ and $V-\log_2(5R_n3^E)$ tends to infinity along its supplied
orders. A returned family exceeding the convenient displayed norm bound can
still meet this actual paid condition. Conversely, small polynomial degree,
rational spanning, or one small vector alone gives no such height estimate.

For the accelerated positive orbit,
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 supplies the exact identity F(z)=1+b_0 for m_j=j+1+epsilon_j and the original ordinary source]].
Consequently the conditional exclusion concerns that restricted run schedule.
It does not cover arbitrary $m_j\ge1$, or supply a reduction from general
cofinal shallow-pd times to such a schedule. L4465 and L528 remain open.

The sign-reflected series uses $w=1-b_0$ and satisfies the same conditional
integer argument. Its native cycles do not have these unbounded run lengths.
For multiplier five, the corresponding proposed coefficient budget
$5^{4n^2+4n}$ gives leading margin $120-72\log_2 5<0$, so this particular
consumer estimate does not provide a quinary exclusion.
