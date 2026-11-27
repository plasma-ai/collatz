---
name: theory/g2_divergence/L11333_exact_local_row_census/_proof
desc: "Elementary completeness, endpoint exceptions, and exact ordinary-source price certificates for the local-row census."
tags: []
sources: []
created: 2026-10-29T10:43:52Z
updated: 2026-10-29T10:43:52Z
---

# theory/g2_divergence/L11333_exact_local_row_census/_proof

This is the author proof of
[[theory/g2_divergence/L11333_exact_local_row_census/_index|L11333]].
Fix $p\in\{3,5\}$ and an integer $X\geq3$.

## The approximation lemma

For a nonnegative rational $x$, every reduced $a/K$ with $K>0$ and
$|x-a/K|<1/(2K^2)$ is a convergent of the ordinary finite continued
fraction of $x$, with the terminal exact convergent included.

Here is an elementary proof. Write its convergents as $p_j/q_j$,
choosing the last index $j$ with $q_j\leq K$ if such a choice reaches
the terminal convergent. Otherwise choose the last $j$ with
$q_j\leq K<q_{j+1}$. The familiar two recurrences for numerators and
denominators give determinant $\pm1$ for consecutive convergents,
and the errors $e_j=q_jx-p_j$ alternate in sign until the final zero.
These facts follow directly by substituting the positive remaining
continued-fraction tail in
$(p_j\alpha+p_{j-1})/(q_j\alpha+q_{j-1})$.

In the nonterminal case, express the integer vector $(a,K)$ in the
unimodular basis $(p_j,q_j),(p_{j+1},q_{j+1})$, with integer
coefficients $r,s$. If $s=0$, its error has magnitude at least $|e_j|$.
The case $r=0$ is incompatible with $0<K<q_{j+1}$. Both coefficients
positive would give $K\geq q_{j+1}$, and both negative would give
$K<0$. For opposite signs, $re_j$ and $se_{j+1}$ have the same sign
(or the latter is zero), again giving error magnitude at least $|e_j|$.
Thus $|e_j|\leq|Kx-a|$. In the terminal case this also holds, since
$e_j=0$.

If $a/K\ne p_j/q_j$, their nonzero integer determinant then satisfies

$$1\leq|a q_j-Kp_j|
\leq q_j|a-Kx|+K|q_jx-p_j|
\leq(q_j+K)|a-Kx|<\frac{q_j+K}{2K}\leq1,$$

a contradiction. This proves the lemma, also when the terminal
denominator is smaller than $K$. Equal initial denominators cause no
problem because the last eligible index was chosen.

## Completeness and sufficiency

Let $(a,b)$ satisfy the claim, put $Z=aX+b$, $K=\operatorname{nonS}(Z)$,
and $P=\max(a,|b|)$. Since $|b|<X/(2K)\leq X/2$ and $a\geq1$,
we have $Z>0$. Write $Z=SK$, where $S=2^up^v$. Then

$$S=\frac{aX+b}{K}\leq\frac{P(X+1)}K
<\frac{X(X+1)}{2K^2}<X^2.$$

Because $K\mid Z$ and $\gcd(a,b)=1$, we have $\gcd(a,K)=1$.
Furthermore,

$$\left|\frac SX-\frac aK\right|
=\frac{|b|}{KX}<\frac1{2K^2}.$$

The lemma puts $a/K$ among the enumerated convergents. Its exact
denominator is at most $X$ because it is a convergent of $S/X$;
the implementation retains the terminal denominator as well.

Conversely, every accepted candidate has $Z=SK>0$, $K$ prime to
$2p$, and $S$ supported on those primes. Thus
$\operatorname{nonS}(Z)=K$, and the checked inequalities and gcd give
exactly the required row. Unique factorization and the distinct
convergents prevent duplicates. There are $O((\log X)^2)$ eligible
smooth numbers and $O(\log X)$ convergents per fraction, giving the
stated candidate count. Integer arithmetic costs are not included in
that count.

For a nonexact convergent with denominator $K$, let $q'$ be the next
denominator and $A'$ its next partial quotient. The remaining tail
$\alpha$ satisfies $A'\leq\alpha\leq A'+1$, and the error formula gives

$$\frac{X}{K+q'}\leq |b|\leq\frac X{q'},\qquad
PK\geq\max\left(aK,\frac X{A'+2}\right).$$

Equality in the upper error bound is possible when the next convergent
is terminal. These bounds do not apply to $b=0$, which is allowed.
A large next partial quotient is necessary for a small nonexact row,
but does not control the independent factor $aK$ and is not a supplier.

## Global minima at one ordinary source

For a prefix $2^tX=p^{s_t}n+C_t$, the primitive original of $(a,b)$ is

$$(A,B)=\frac{(p^{s_t}a,\,2^tb+C_ta)}
 {\gcd(p^{s_t}a,2^tb+C_ta)}.$$

The prefix map is invertible over the rationals, so distinct primitive
local rows with positive first entry give distinct primitive originals.
The complete normalization in
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328]]
also gives $K=\operatorname{nonS}(E)$ for $E=An+B$ and

$$QK\leq\frac{|E|}{A+|B|}\leq n,\qquad
N=\frac PQ\geq\frac{PK}{n}.$$

Here positivity and integrality of the single fixed $n$ are essential.
The same normalization calculation replaces 3 by 5 for the five map.
An omitted row therefore has $N\geq X/(2n)$. Sorting the included
$N$ values and adding two copies of this outside threshold gives a
rigorous lower bound for the global two-row product. If the second
included value is strictly below the threshold, the first two included
rows give the exact global minimum. Similarly, two included rows certify
the global minimum of $(P_1K_1)(P_2K_2)$, since every omitted $PK$ is
at least $X/2$.

These statements quantify over all primitive local rows. They do not
assert literal partial-clearing provenance or that a typical state
models the states of one hypothetical divergent orbit. The five-map
and signed-three cycle controls do not acquire unbounded positive states
from this finite census.
