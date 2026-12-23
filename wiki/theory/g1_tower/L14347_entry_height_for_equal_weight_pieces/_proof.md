---
name: theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_proof
desc: |
  Use the common piece multiplier to separate digit sums.
  Equal records at every lag force a large power of three
  to divide their nonzero difference. Compare the resulting
  height with growth on the earlier plateaus.
tags: []
sources: []
created: 2026-12-23T00:45:45Z
updated: 2026-12-23T00:45:45Z
---

# theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_proof

***

This proves [[theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_index|the entry bound and both fixed-seed conclusions of L14347]]
using the block recurrence and an entropy estimate.
All logarithms are binary.

## Growth between successive pieces

Use $M,a,\alpha,\lambda,f$ as on the card and put
$q=2d$, $n=\lfloor fM/q\rfloor$, $t=\lfloor d/4\rfloor$.
Write $X,X'$ for the integers before and after a single
letter $b$. Each odd step multiplies the coordinate $X+1$
by $3/2$. The even steps divide the result after subtracting
one. Thus
$$
 2^{a+b}X'=3^dX+3^d-2^d,\qquad
 X'+1=\gamma_b(X+1)+1-2^{-(a-d+b)},\qquad
 \gamma_b=\frac{3^d}{2^{a+b}}>2.                              \tag{2}
$$
The last addition lies between zero and one, since $a>d$
for $d\ge6$. In particular $X'+2<\gamma_b(X+2)$.

Let $Y_i$ be the entry to piece $u_i$ for $0\le i<n$,
with $Y_0=y$ and $Y_n$ the value after the last such piece.
Every piece has $d$ ones, so (2) gives
$$
 QY_{i+1}=RY_i+C_{u_i},\qquad
 Q=2^{q(a+1/2)},\qquad R=3^{dq},
$$
with $C_u$ a positive integer depending only on $u$ at this
depth. The multiplier $R/Q$ equals $2^{q\lambda}$. Hence
$$
        Y_{i+1}>2^{q\lambda}Y_i,\qquad
        Y_n<2^{qn\lambda}(y+2).                              \tag{3}
$$

## Matching all lag sums

For large $d$ put
$$
 s=\lfloor q\lambda\rfloor,\qquad
 r=\left\lfloor\frac{(1-d^{-1/4})ns}{t(s+d/2+3)}\right\rfloor.
$$
Then $1\le r<n$ and $r/n=O(1/d)$, uniformly for
$3/2\le\lambda\le5/2$. Choose independent uniform integers
$c_i\in\{0,\ldots,2^s-1\}$ for $r\le i<n$. For each lag
$1\le j\le r$ and each occurring piece $u$, record
$$
                  \sum_{\substack{r\le i<n\\u_{i-j}=u}} c_i .
$$
There are at most $rt$ records.

For any such sum $V$ add an independent uniform variable on
$[0,1)$. The resulting density is constant on unit intervals,
so its differential entropy is the discrete entropy of $V$.
Its variance is at most $(n2^{2s}+1)/12$. A density $p$ with
variance $v$ has differential entropy at most
$\tfrac12\log(2\pi e v)$ by comparison with the Gaussian $g$
of the same mean and variance. Indeed
$\int p\log(g/p)\le0$ by concavity of the logarithm, and
$-\int p\log g=\tfrac12\log(2\pi e v)$. It follows that each
record costs at most $s+\tfrac12\log n+3\le s+d/2+3$ bits.

Joint entropy is at most the sum of marginal entropies, by the
same logarithm inequality applied to the joint law and the
product law. Thus the entropy of all records is at most
$$
       rt(s+d/2+3)\le(1-d^{-1/4})ns<(n-r)s
$$
for large $d$. The last quantity is the input entropy.
An injective recording would preserve it, so two distinct
digit lists have identical records.

## Divisibility and size

Let $w_i$ be the first list minus the second and put
$Z=\sum_{i=r}^{n-1}w_iY_i$. For $r\le i<n$ iteration gives
$$
 Q^rY_i=R^rY_{i-r}+\sum_{j=1}^r R^{j-1}Q^{r-j}C_{u_{i-j}}.
$$
On multiplying by $w_i$ and summing over $i$, every offset
cancels by the record at its lag and piece. Thus $R^r\mid Q^r Z$,
and $R^r\mid Z$ by coprimality.

By (3), $(2^s-1)Y_i<Y_{i+1}-Y_i$. At the last differing
digit $k$ the earlier terms have total absolute value less
than $Y_k$, while $|w_k|Y_k\ge Y_k$. The same telescoping
inequality bounds each original nonnegative digit sum by
$Y_n$. Consequently
$$
         R^r\le |Z|<Y_n<2^{qn\lambda}(y+2).
$$
Taking logarithms yields
$$
 \frac{\log(y+2)}M>\frac{qn}M\left(\alpha\frac{dr}{n}-\lambda\right).
$$
Here $qn/M=f+O(d/M)$ and
$$
 \frac{dr}{n}
  =(1-d^{-1/4})\frac{d}{t}\frac{s}{s+d/2+3}+O(d/n)
  =\frac{8\lambda}{2\lambda+1/2}+o(1).
$$
The error is uniform since $s=2d\lambda+O(1)$,
$3/2\le\lambda\le5/2$ and $d/n\to0$ at fixed $f>0$.
This proves (1).

## Comparison with earlier plateaus

Write $A(v)=8\alpha v/(2v+1/2)-v$. Its derivative
$4\alpha/(2v+1/2)^2-1$ is negative on $[3/2,5/2]$.
Hence $A(\lambda)\ge40\alpha/11-5/2>3.26349$.
If $fA(5/2)>3$, (1) exceeds three by a fixed margin
for large $d$. In particular $\log(y+2)>3(M-d)$.

For a fixed seed $x$ following the schedule from depth six
let $y_d$ be its entry to depth $d$ and $\theta_h=\{\alpha h\}$.
By (2) each letter at depth $h$ increases $\log(X+2)$ by
at most $2+\theta_h$. Therefore
$$
 \frac{\log(y_d+2)}{M_d}
 \le \frac{\log(x+2)}{M_d}+
       \sum_{k=1}^{d-6}2^{-k}(2+\theta_{d-k}).                \tag{4}
$$
The upper limit is at most three, proving the first exclusion.

Suppose now that $\theta_d$ tends to $\{\alpha\}$ from above.
For $k=1$ the fractional part in (4) tends to zero. For every
fixed $k\ge2$ it tends to $\{-(k-1)\alpha\}$, by irrationality
of $\alpha$. The geometric tails are uniformly small. Thus
along these depths
$$
 \limsup\frac{\log(y_d+2)}{M_d}
 \le 2+\tfrac12\sum_{j\ge1}2^{-j}\{-j\alpha\}<2.25375.
$$
In contrast, $\lambda\to\alpha+1/2$ and
$0.64A(\alpha+1/2)>2.28869$, proving the second exclusion.

For the numerical comparisons use
$$
 1.584962<\frac{1054}{665}<\alpha<\frac{4701}{2966}<1.584963,
$$
by $2^{1054}<3^{665}$ and $3^{2966}<2^{4701}$. For the series
use $\{-j\alpha\}=\lceil j\alpha\rceil-j\alpha$. The ceilings
through $j=16$ are
$2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26$.
Adding at most $2^{-17}$ for the remaining contribution
bounds the displayed upper limit by
$2+(240974-131054\alpha+1)/2^{17}$.
