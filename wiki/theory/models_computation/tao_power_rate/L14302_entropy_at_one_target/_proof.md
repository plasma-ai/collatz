---
name: theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_proof
desc: |
  Truncate Bernoulli product weights on short intervals.
  Control the mean truncation cost by pair probabilities.
  Mix families whose middle blocks have odd fractions
  one and one third.
tags: []
sources: []
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_proof

***

For [[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
## Weights

All logarithms are binary. Divide the times into consecutive
intervals $B$ of fixed length $b$ and at most one shorter interval.
Give each subword $v$ weight $0\le w_B(v)\le1$ with
$\sum_{|v|_1=j} w_B(v)\le3^j$ at every count $j$.
Fix the count in each interval. Read the intervals and their bits
backwards, replacing zero by $E$ and one by $EO$. The product
estimate of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof|L14301]]
applies with $K=b$, $H\le d\le2H$ and every maximum factor at most
one. Every legal word has $Y=y$ modulo three to the total count.
Summing over at most $(b+1)^{\lceil H/b\rceil}$ count lists and
using relative entropy against the normalized weights gives
$$
 \operatorname{Ent}(W)\le \sum_B\mathbb E[-\log_2 w_B(W_B)]
   +\lceil H/b\rceil\log_2(b+1)+o_b(H)
$$
when the weights are positive on the support.

With $r_i=\min(p_i,1/3)$ use factors $1-r_i$ on zero and $3r_i$
on one. Their product is at most one and is $3^j$ times the
Bernoulli product probability at count $j$. The mean cost is
$\sum_i g(p_i)$. Let $H$ and then $b$ tend to infinity.
Uniform continuity permits replacing $p_i$ by $a_i$ at total
cost $o(H)$.

## Pairs

For $0<\delta<1/3$ put $r_i=\max(a_i,\delta)$. Use the same
factors, now clipping each interval product at one. The cost is
the positive part of the negative logarithm $L_B$ of the original
product. The mean of $L_B$ at the prescribed marginals is
$$
 M_B=\sum_{i\in B}\left(f(a_i)+
        D_2(\operatorname{Bern}(a_i)\Vert\operatorname{Bern}(r_i))\right)
 \ge0 .
$$
Each relative entropy in bits is at most $-\log_2(1-\delta)$ by
convexity on $[0,\delta]$ and equality of the laws above $\delta$.
The coefficients of the bits in $L_B$ are bounded in terms of
$\delta$. Hence the absolute errors in the means sum to
$o_\delta(H)$. The variances sum to $O_\delta(H)+o_{\delta,b}(H)$
by expanding and applying the marginal and pair assumptions at
lags one through $b-1$. The sum of standard deviations is at most
$O_\delta(H/\sqrt b)+o_{\delta,b}(H)$ by Cauchy–Schwarz.
Add this to the mean error to bound the excess of the expected
costs over $\sum_B M_B$. Take limits in the order $H,b,\delta^{-1}$.

## Sharpness

Choose rational $1/3<p<p_*$ below any proposed larger ceiling
and a large fixed integer $M$. Use blocks of lengths $ML,L,L$
with probabilities $1/3,p,0$ respectively. Take $3\mid L$ and
$pL$ integral. Choose an odd unit $y$ with
$z=2^Ly\equiv-1\bmod 3^{L+1}$. End both families with the $L$
halvings from $z$.

In family one, reach $z$ by $L$ odd moves from
$u=2^L(z+1)/3^L-1$. The sites are $2^{L-i}3^i(z+1)/3^L-1$.
The start $u$ of this segment is prime to six and exceeds $y$
for large $L$. Prepend strict paths to $u$ from
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
with bias $p_1=1/3-(1-p)/M$.

In family two, reach $z$ with $L/3$ odd moves in $L$ steps.
Choose $2\le j\le5$ with $2^jz$ equal to 4 or 7 modulo nine.
The two candidates with residue one modulo three differ by a
factor four, which cycles $1,4,7$. The unit $(2^jz-1)/3>z$
reaches $z$ in one odd move and $j-1$ halvings. Fill the preceding
$L-j$ times by L14148 at bias $(L/3-1)/(L-j)$. At every resulting
unit fill the initial $ML$ times with bias $p_2=1/3+(p-1/3)/M$.
One can use the same number of initial paths at each unit. Indeed
thin to the least size by uniform sampling without replacement.
This size is exponential at rate $M f(p_2)$ per $L$ by uniformity.
The variance of each sample mean is at most the reciprocal size,
so one can retain all marginal estimates at each unit separately.

All paths have $(M/3+p)L$ odd moves and every earlier site exceeds
$y$. Their two log sizes divided by $L$ tend to $M f(p_1)$ and
$M f(p_2)+f(1/3)$. Mixing in proportions $(3p-1)/2$ and
$3(1-p)/2$ gives the prescribed marginals with $o(H)$ summed
absolute error. This error bound on the first block is uniform
in the entry to the second block.

Using $f'(1/3)=-\log_2(3/2)$ and $f(1/3)=(2/3)\log_2(3/2)$,
both rates equal $M f(1/3)+(1-p)\log_2(3/2)+O(1/M)$.
They exceed $M f(1/3)+f(p)$ for large fixed $M$ by strict concavity.
Choose a common intermediate rate and sample exponentially many
paths in the specified proportions from these disjoint families.
The same variance bound and a union bound give a uniform subset
with all sampling errors at most $1/L$. Its entropy exceeds
$\sum_i f(a_i)$ by a positive multiple of $H$.
