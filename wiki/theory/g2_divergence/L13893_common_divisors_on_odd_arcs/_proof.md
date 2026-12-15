---
name: theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_proof
desc: |
  Use a primitive pair for the two endpoints. For a list,
  divide the displaced integers by their common part outside
  the fixed primes before counting the lengths of the gaps.
tags: []
sources: []
created: 2026-12-15T13:23:28Z
updated: 2026-12-15T13:23:28Z
---

# theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_proof

[[theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_index|..]]

***

Use the notation of the [[theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_index|statement]].
By the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
for coprime integers $U>V>0$ and $\epsilon>0$,
$$
             U^{-\epsilon}\ll_\epsilon V(U-V)|UV|_2|UV|_3.     \tag{5}
$$
Use the forms $V,U-V$ at infinity and $U,V$ at two and three.
Each pair is independent. Each exceptional rational line has at
most one positive primitive pair, and the product is nonzero
there. Absorb the finitely many exceptions into the constant.

## Two odd sites

Put $x=x_i$, $y=x_j$, $m=j-i>0$, $h=A_j-A_i$ and
$g=\gcd(x,y)$. Set
$$
 U=2^h y/g,\qquad V=3^m x/g,\qquad F=2^h y-3^m x.
$$
The pair is primitive since $x$ is odd and $3\nmid y$ by the
last odd step. The starting site may be divisible by three.
Expanding over the arc gives
$$
 0<\frac F{2^h}
  =\sum_{l=i}^{j-1}3^{j-1-l}2^{A_l-A_j}
  \le\sum_{l=i}^{j-1}3^{j-1-l}2^{l-j}
  =(3/2)^m-1 .
$$
Here $U-V=F/g$. The product in (5) is at most
$V(U-V)2^{-h}3^{-m}=xF/(2^h g^2)$.
Also $U\le 4^m x/g$ since $3x_l+1\le4x_l$.
As $x_{l+1}+1\le(3/2)(x_l+1)$,
$$
 x(3/2)^m\le(x_0+1)(3/2)^j,\qquad U\le4^j(x_0+1).
$$
This proves (1).

## A common divisor on a list

Put $C=\prod_i a_i$ over the entries, so $\log C=o(N)$.
For each entry take
$$
 Z_i=2^{A_i}3^{N-i}x_i,\qquad
 E_i=C\,2^{A_i}3^{N-i}(x_i-b_i/a_i).
$$
The $E_i$ are distinct nonzero integers. They have $O(N)$
bits since $2^{A_i}x_i\le4^i x_0$ and $x_i\ge1$.
Each $E_i$ is divisible by $d$ because $a_i\mid C$ and
$d\mid w_i$. As $d$ is prime to every member of $\mathcal P$,
$$
 B(E_i/d)=B(E_i)\ge A_i+\theta(N-i)+B(w_i).
$$

Apply the [[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|integer inequality of L13851]]
to the integers $E_i/d$, along the path from zero through the
list in its given order. The sum of the log lengths on the right
is the corresponding sum for the $E_i$ minus $r\log d$.

For the initial edge, $\log |E_i|\le\log Z_i+o(N)$.
For successive entries $i\le j$, one has
$Z_{l+1}/Z_l=1+1/(3x_l)$, so
$$
 \frac{|E_j-E_i|}{C Z_j}
 \le \sum_{l=i}^{j-1}\frac{1}{3x_l}
     +\frac{|b_i|}{a_i x_i}+\frac{|b_j|}{a_j x_j}
 \le 2^{-\min_{i\le l\le j}H_l+o(N)}.
$$
This includes $i=j$. In the resulting sum each
$\log Z_j=A_j+\theta(N-j)+\log x_j$ cancels the two scale
terms on the left. Bound $\log x_j$ by $H_j$ to get (2).
At each fixed prime the sum of the valuations covers $r$
times their minimum, proving the comparison with the full gcd.

## Fixed starts and cycles

At distinct unshifted dates the normalized quantities are
distinct because $Z_i$ increases strictly. Each rise from a
minimum on $[i,j]$ to $H_j$ is at most $c(j-i)$, and the
initial term is at most $H_0+c i_{\rm first}$. Thus the right
side of (2) is at most $H_0+cN+o(N)$, giving (3).

Take a cycle with $k$ odd departures and $n$ halvings on the
shortcut map. Cut it at its least odd site $u$. The product
over a lap gives
$$
 1<2^n/3^k=\prod_{l<k}(1+1/(3x_l)),\qquad
 1-3^k/2^n\le \sum_{l<k}1/(3x_l+1)\le k/(3u).
$$
In particular $k<n/\theta$. By (5) at $U=2^n,V=3^k$,
$2^{-\epsilon n}\ll_\epsilon 1-3^k/2^n$.
Hence $\log(u+1)=o(n)$ as $\epsilon$ is arbitrary.
Apply (2) with $N=k$ and $x_0=u$. Here $n\le2k$ by the
same product, so $k$ tends to infinity. The result follows
from $ck<(1-1/\theta)n$.

## A varying start

For each fixed $r\ge2$ let $m$ tend to infinity and put
$N=(r-1)m$, $D=3^m-2^m$. Choose even $2D<t\le4D$ with
$2^N t\equiv1\bmod D$, possible since $D$ is odd.
The sites $x_l=2^{N-l}3^l t-1$ for $0\le l\le N$ are odd with
every gap one. Select the $r$ multiples of $m$ from zero to $N$.
Since $2^m\equiv3^m\bmod D$, each selected site is divisible
by $D$. Their gcd divides $2^m x_m-3^m x_0=D$.
With $\mathcal P=\{2,3\}$, the common part in (2) is $D$.
The heights increase, so the right side before the error is
$$
        H_N=\theta N+\log t=r\log D+O_r(1).
$$
For $r=2$ this also shows that the main factor
$(x_0+1)(3/2)^m$ in (1) can be within a constant factor of
the squared gcd. The start varies in this example.

## Different divisors of a single modulus

For two selected odd sites $x,y$ separated by $h$ shortcuts
with $m$ odd departures, their gcd divides $2^h y-3^m x$.
This is positive because the initial departure is odd.
It is at most $3^h-2^h$, by induction since an odd shortcut
multiplies the previous correction by three and adds the
previous power of two, and an even shortcut leaves it unchanged.
Thus $\log\gcd(x,y)\le\theta h$.

Order the selected dates and partition them into consecutive
groups of size $b$, the last possibly shorter. In one group,
count each prime power $p^e$ dividing $M$, $e\ge1$, with
weight $\log p$ at every site it divides. The first occurrences
cost at most $\log M$ altogether. The rest cost at most the sum
of the pairwise log gcds within the group, since $t-1\le\binom t2$
for each level occurring $t\ge1$ times.

Each gap within the group contributes to at most $b^2/4$ pair
distances. The group spans sum to at most $L$, so the sum
in (4) is at most
$$
              \lceil s/b\rceil\log M + \theta b^2 L/4.
$$
Taking $b=\lceil s^{1/3}\rceil$ proves (4).
