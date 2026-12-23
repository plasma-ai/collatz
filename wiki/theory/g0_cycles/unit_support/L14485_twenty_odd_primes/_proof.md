---
name: theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_proof
desc: |
  Extend descent by one octave, bracket the period ratio
  by neighbors and count the radicands that can supply
  two new primes at a given index. Use residue classes
  to count the rows with exactly one halving.
tags: []
sources: []
created: 2026-12-23T04:48:40Z
updated: 2026-12-23T04:48:40Z
---

# theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_proof

***

We prove the [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|prime support bounds]]
using two finite checks from L13889, one more octave of
[finite evidence](evidence/_index.md) and the Pell count of L14036.

## The additional octave

Let $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs.
The checks in
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|L13889, Between the cuts and After the second cut]]
give a strict drop from every start in $[2^{24},2^{39})$ and
from every odd start strictly between one and $2^{24}$.
Even starts halve, so all positive starts below $2^{39}$ reach one.

For $2^{39}\le x<2^{40}$, it suffices to find a strict drop or
show $x\equiv2\pmod3$. In the latter case $(2x-1)/3$ is a
positive odd integer smaller than $x$ mapping to $x$. Either
condition suffices by strong induction, since a smaller integer
reaching one cannot pass through $x>2$ after its first hit.

To verify the disjunction, extend $T(0)=0$. At depth $j$ the row
for residue $r$ gives
$$
 T^j(2^jq+r)=pq+v,\qquad
 0\le r<2^j,\qquad 2^{39-j}\le q<2^{40-j}.
$$
Initially $(r,p,v)=(0,1,0)$. If $p<2^j$ and $v\le r$, the
whole row drops because $q>0$. Otherwise split $q=2q'+b$,
$b\in\{0,1\}$. The child residue is $r+2^j b$, the intercept
is $T(v+pb)$ and the slope is $p$ or $3p$ according as $v+pb$
is even or odd. The two child intervals of $q'$ are identical
and their original inputs disjoint.

At depth $30$ loop over the surviving rows and $512\le q<1024$.
Set aside inputs congruent to two modulo three. Starting from
$pq+v$ test for a drop at once and after up to $128$ blocks of
eleven steps. Each block uses the same row identity on its low
eleven bits. Whenever the current value is at least $2^{57}$
before an advance, or the blocks run out without a drop, test
the original input directly for a drop within $4096$ shortcuts.

| Disjoint outcome | Inputs |
| --- | ---: |
| Whole row drops | 543216921600 |
| Smaller odd predecessor | 2179630099 |
| Tested individually | 4359262189 |

The $329160$ direct restarts are included in the last row.
All individual tests give a drop. This proves arrival for all
positive starts below $2^{40}$.

## The period and support

Let $n$ be the least period of a positive cycle other than
$\{1,2\}$. Its $K$ odd sites satisfy
$3y_i+1=2^{a_i}y_{i+1}$ in cyclic order, with $\sum_i a_i=n$.
Each is prime to three by its incoming equation. By multiplying,
$$
 \frac{16785921}{10590737}<\log_2 3<\frac nK
 \le\log_2(3+2^{-40})<\frac{301994}{190537}.
$$
For the outside comparisons, put
$$
 L_u=2\sum_{i=0}^{29}\frac{1}{(2i+1)u^{2i+1}},
 \qquad U_u=L_u+\frac{2}{61u^{59}(u^2-1)}.
$$
Integrating the geometric series gives
$L_u<\ln((u+1)/(u-1))<U_u$ for $u>1$.
Write the two outer fractions as $p/q$ and $a/b$. Exact
substitution gives $(p-q)U_3<qL_5$ and
$b(U_5+1/(3\cdot2^{40}))<(a-b)L_3$. Use $\ln(1+t)<t$ for
$t>0$. Since $aq-pb=1$, the pair $(n,K)$ equals
$(aK-bn)(p,q)+(qn-pK)(a,b)$ with positive integral coefficients.
Thus
$$
 K\ge10781274,\qquad n\ge17087915.
$$

Write $S$ for the primes dividing the odd sites and $w=|S|$.
For each row factor $3y_i(3y_i+1)=Dv^2$ with $D$ squarefree.
Thus $D=3\cdot2^e\prod_{p\in T}p$ for $e\in\{0,1\}$ and
$T\subseteq S$. By
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|L14036, Two new primes at each index above one]],
the number of rows for fixed $D$ is at most
$$
 1+\lfloor(w-|T|)/2\rfloor,\qquad
 K\le(w+3)2^{w-1}.
$$
At $w=19$ the second bound gives only $5767168$. Hence $w\ge20$.

## Exactly twenty primes

Suppose $w=20$ and $\max S\le127$. We use the indices in the
same proof of L14036. For each $D$ there is a unit
$\eta=X_1+Y_1\sqrt D$ of norm one with odd constant coefficient.
Rows use distinct positive indices $j$ prime to six in
$\eta^j=X_j+Y_j\sqrt D$. At each occurring $j>1$, **two distinct**
primes $\ell\in S\setminus T$ have $j$ as the first positive
index with $\ell\mid Y_j$. As $\ell\nmid D$, reduction in a
field containing $\sqrt D$ identifies that index with the order
of $\eta^2$. Frobenius either fixes $\eta$ or inverts it. Thus
$2j\mid\ell-1$ or $2j\mid\ell+1$, giving $j\le64$.

Here are all candidate counts before restricting to $S$ or
deleting $T$. They follow by testing the primes from $5$ through
$127$ in the two residue classes.

| $j$ | Number of candidates |
| --- | ---: |
| $5,7$ | $12,9$ respectively |
| $11,13,17,19$ | $5,3,3,2$ respectively |
| $23,25,29,31,35,37,41,49,53,55$ | one each |
| $43,47,59,61$ | zero |

For a fixed index with $s$ candidate primes in $S$, the fraction
of subsets $T$ omitting at least two candidates is
$1-(s+1)/2^s$, increasing in $s$. Count index one and indices
five and seven in every radicand. The other four possible
indices contribute at most the indicated fractions of the
$2^{21}$ radicands. Thus
$$
 K\le 2^{21}\left(3+\frac{13}{16}+\frac12+\frac12+\frac14\right)
 =10616832<10781274.
$$
This counts pairs $(D,j)$ once each. The upper bound allows
the same prime to serve different indices, so no independence
of their tests is needed. It follows that $\max S\ge131$ if
$w=20$.

For $w\ge21$ the smallest possible $21$ primes start at five
and end at $83$. Since $79\cdot83>131$, in both cases
$$
 \max S\ge83,\qquad \prod_{p\in S}p
 \ge131\prod_{5\le p\le73\text{ prime}}p
 =889264693083603693955232229095.
$$

## Residue restrictions

There are $K_1\ge2K-n>2K/5$ rows with $a_i=1$, by the period
ratio above. For each such row $e=1$, $y_i\equiv3\pmod4$
and $y_{i+1}\equiv2\pmod3$. The endpoints are coprime and
their product has squarefree part $\prod_{p\in T}p$.

Let $H$ be the subgroup generated by $S$ modulo $24$.
It contains every $y_i$ modulo $24$. The units form a group
of order eight and exponent two. Of the seven subgroups of
order four, six are impossible.

* In $\{1,5,13,17\}$ all sources are one modulo four. In
  $\{1,7,13,19\}$ all targets are one modulo three. Either
  rules out $a_i=1$.
* In $\{1,7,17,23\}$ the only sources of a single halving are
  $7,23$. Their targets are $11$ or $23$ modulo $24$, forcing
  $23$ forever with strictly increasing values.
* In $\{1,11,13,23\}$ a source $11$ goes to $5$ or $17$.
  Thus $11$ is impossible and $23$ again forces endless growth.
  The remaining sources give no single halving.
* In $\{1,5,19,23\}$ eliminate $23$ as before. A single
  halving from $19$ must end at $5$, which takes at least three
  halvings. The other residue $1$ takes two. This gives $n\ge2K$.
* In $\{1,5,7,11\}$ the only single halvings are $7\to11$
  and $11\to5$. A departure from $5$ takes at least three
  halvings, at least four if its target is $7$ or $1$ by reduction
  modulo three. Between consecutive visits to $5$ the possible
  final strings of single halvings are empty, $11\to5$ or
  $7\to11\to5$. In the last case the first departure takes
  at least four halvings. Visits to $1$ cost two each. Thus
  $n\ge2K$ also here, including a lap avoiding $5$.

All single-halving transitions used here follow by testing
the two lifts modulo $48$. Every subgroup of order at most two
lies in more than one subgroup of order four. Thus either $H$
is the full group or $H=\{1,11,17,19\}$.

In the latter case a source $1$ or $17$ takes two halvings and
ends at $1$ or $19$. A source $11$ or $19$ takes one and ends
at $17$. Consequently no site is $11$ and a single halving
always goes from $19$ to $17$. Since unit squares are one
modulo $24$, its subset $T$ must have product $11$ modulo $24$.
Choose two basis primes for $H$ from $S$. Each subset of the
remaining primes has exactly one completion to product $11$.
The mean number of omitted primes in those $2^{w-2}$ subsets
is at most $(w-2)/2+2$. Hence
$$
 K_1\le2^{w-2}(1+(w+2)/4).
$$
At $w=21$ this is $3538944<2K/5$. The bound is increasing,
so $w\ge22$. The twenty-second prime in those four classes
is $233$.
