---
name: theory/g2_divergence/L14483_linear_ramp_prefix_bound/_proof
desc: |
  Convert a parity prefix into an approximation to a
  Tschakaloff value. Use consecutive determinants after
  removing the factor at zero, then cover log heights
  by exact intervals and a final cubic inequality.
tags: []
sources: []
created: 2026-12-23T04:46:15Z
updated: 2026-12-23T04:46:15Z
---

# theory/g2_divergence/L14483_linear_ramp_prefix_bound/_proof

***

We prove the [prefix bound](_index.md) using
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]]
and the finite estimates of
[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_proof|L14482, Sections 1 to 3]].
All logarithms below are binary.

## 1. The series and the determinant

Let $\xi$ have the specified infinite parities, and put
$q=3/2$, $c(j)=j(j+1)/2$ and
$\theta=\sum_{j\ge0}2^j q^{-c(j)}$ in $\mathbb Q_2$.
In the coordinate $y=x+1$, reversing the $j$th block
takes the next coordinate to $q^{-j}(2y-1)$.
Iteration gives
$$
 \xi+1=-\sum_{j\ge1}2^{j-1}q^{-c(j)}=(1-\theta)/2
$$
because the final coordinate lies in $\mathbb Z_2$ and
its multiplier tends to zero. Hence for $A=2x+1$,
$H=x+1$ and $s=\log H$, L30(ii) gives
$v_2(A+\theta)\ge L+1$. Suppose $2^L>H^7$.
Then $v_2(A+\theta)>7s$.

Use $W$ from Section 2 of L14482 with $p=2$, $\alpha=2$,
$N=0$ and $\Delta=z^{e_0}$ from Section 3 there. Put
$D_n=d_{0,n}-e_0$. Summing $c(2i)$ and subtracting
$(n-1)b_i-b_i^2$ with $b_i=\min(i,\lfloor(n-1)/2\rfloor)$
gives
$$
 D_n=\frac{11n^3-8n}{24}\quad(n\text{ even}),\qquad
 D_n=\frac{11n^3-11n}{24}\quad(n\text{ odd}).
$$
Thus $W(A,1)=2^{D_n}q^{-e_0}V_{0,n}(q,A,1)$ is integral.
Identity (1) there gives the valuation at degree $k$
in $W(-\theta+Z,1)$ as
$$
 a(n-k),\qquad
 a(m)=\sum_{i<m}c(2i)+\sum_{j<m}\big((j+1)m+m+j\big)
     =\frac{7m^3+9m^2-4m}{6}.
$$
For at least one $n$ of any two successive positive orders,
$W(A,1)$ is nonzero. At such an order,
$$
 \min_{0\le k\le n}\{a(n-k)+7ks\}
 \le v_2(W(A,1))\le\log|W(A,1)|.
$$

For the ordinary absolute value, the sum of the positive
real terms $2^j q^{-c(j)}$ is below five. Indeed the sum
through $j=5$ is $65594479/14348907$ and every subsequent
term is less than one fifth of the preceding one.
The tail is thus below one quarter of term five.
Every entry of index $l$ has size at most $q^{c(l)}(A+5)$.
The degree calculation in Section 1 of L14482 gives
$$
 |W(A,1)|\le n!\,3^{D_n}(A+5)^n<n!\,3^{D_n}(6H)^n.
$$
It therefore suffices to find consecutive orders for
which, at both orders and for every $0\le k\le n$,
$$
 a(n-k)+(7k-n)s\ge\log(n!)+D_n\log 3+n\log 6.
 \tag{1}
$$

## 2. Finite heights

The [integer and fraction calculation](evidence/_index.md)
checks the bound by direct iteration for $1\le x\le1360$.
For the next range use $3^{306}<2^{485}$ and let
$b_n$ be the bit length of $n!$. Replace the right side
of (1) by the larger rational number
$$
 b_n+n+\frac{485}{306}
       \left(\frac{11n^3-8n}{24}+n\right).
 \tag{2}
$$
For each $n=5,\ldots,560$ intersect the resulting
half-lines with $s\ge0$. When $7k=n$, check the constant
inequality. For a pair $n,n+1$ take the larger of their
lower endpoints and the smaller of their upper endpoints.

The $555$ pair intervals are nonempty. The first starts at
$25475/2448<\log 1361$ by raising to power $2448$.
Each next lower endpoint is at most the preceding upper
endpoint. The last upper endpoint is
$23798368511/181968\ge (18/49)560^2$.
Thus every $s$ from $\log 1361$ through $(18/49)560^2$
has the required pair.

## 3. All remaining heights

Write $c=18/49$ and choose $n_0\ge560$ with
$cn_0^2\le s<c(n_0+1)^2$. For $n=n_0$ or $n_0+1$,
$|s-cn^2|\le c(2n+1)$. Put $t=k/n$. The identity
$$
 \tfrac76(1-t)^3+c(7t-1)=
 \tfrac{36}{49}+\tfrac76(t-1/7)^2(19/7-t)
$$
bounds the cubic part from below. Since $|7k-n|\le6n$
and $a(n-k)\ge7(n-k)^3/6-2n/3$, the left side of (1)
is at least
$$
 (36/49)n^3-6nc(2n+1)-2n/3.
$$
Also $\log(n!)\le n\log n<n^2/10$ since $60^{10}<2^{60}$
and $(61/60)^{10}<2$ imply $n^{10}<2^n$ by induction
for $n\ge60$. Subtract the right side of (1), use
$\log 3<485/306$ and divide by $n^2$. The result is at
least
$$
 \frac{2969}{359856}n-\frac{2209}{490}
 -\frac{6c+2/3+1+485/306}{n}.
$$
This is increasing and positive at $560$, so both orders
satisfy (1), giving the contradiction.
