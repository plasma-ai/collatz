---
name: theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities
desc: |
  After the first parity word, the leading
  entropy of every fixed number of disjoint
  future parity intervals follows the remaining
  height, subject to the initial entropy cap.
tags: []
sources: []
id: L13841
statement: |
  Use binary logs. Fix 0<p<1 and C>0. Let X=B+MV,
  B>=0, 0<=V<2^N and M a positive integer at most
  2^(CN) supported on a fixed finite set of odd primes.
  Suppose the first N shortcut parities have relative
  entropy o(N) from independent bias p. Put Y=T^N X,
  D_N=p N log 3+log M, C_N=min(N H_2(p),D_N),
  beta=1-(log 3)/2. For a fixed number of disjoint
  intervals [j_i,j_i+t_i) in time order starting at
  nonnegative dates from Y, the joint parity entropy
  is the minimum of C_N, sum t_i and all
  sum_(l<i) t_l+(D_N-beta j_i)_+, up to o(N).
  Through j=D_N/beta the odd counts from Y equal j/2
  and log(1+T^j Y) equals D_N-beta j+log(1+B/(M 2^N)),
  simultaneously up to o(N) in probability.
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13840]
created: 2026-12-13T13:34:08Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_proof|_proof]]: Use actual counts to choose the odd
multipliers in the endpoint observations.
Extend the count estimate a fixed number
of times before taking limits.

***

**After all the input bits have been used, the next
parities have full entropy to leading order up to a
predictable length. One can restart the observation
at any future date.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on nonnegative integers.
Write $W_n(x)$ for the ordered parities through $T^{n-1}x$
and $J_n(x)$ for their sum. Use binary logs and entropies
and least residues $[\,\cdot\,]_m$. Fix $0<p<1$, a finite
set of odd primes containing three and a constant $C>0$.
Take an integer $M\ge1$ supported on these primes with
$R=\log M\le CN$ and any integer $B\ge0$. Suppose
$$
 X=B+M V,\qquad V\in\{0,\ldots,2^N-1\},\qquad
 D(W_N(X)\Vert\operatorname{Bern}(p)^N)=o(N).
$$
Here $D$ is relative entropy. Set
$$
 Y=T^N X,\quad \theta=\log 3,\quad a=p\theta,\quad
 h=H_2(p),\quad D_N=aN+R,\quad C_N=\min(hN,D_N).
$$

Put $\beta=1-\theta/2$. Take any fixed number of disjoint
intervals $[j_i,j_i+t_i)$ of nonnegative integer dates in
chronological order. Then
$$
 \begin{aligned}
 H\big((W_{t_i}(T^{j_i}Y))_i\big)
 &=\min\left\{ C_N,\ \sum_i t_i,\
       \min_i\left(\sum_{\ell<i}t_\ell+(D_N-\beta j_i)_+\right)\right\}
       +o(N),\\
 H(T^jY)&=\min\{C_N,(D_N-\beta j)_+\}+o(N)
                                  \qquad(j\ge0).
 \end{aligned}                                                 \tag{1}
$$
Jointly for $0\le j\le D_N/\beta$,
$$
 \begin{aligned}
 J_j(Y)&=j/2+o_{\Pr}(N),\\
 \log(1+T^jY)&=\log(1+B/(M2^N))+D_N-\beta j+o_{\Pr}(N).
 \end{aligned}                                                 \tag{2}
$$
The errors in (1) are uniform in dates and lengths.
In (2) the maximum absolute errors divided by $N$ tend
to zero in probability. As in [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]],
assume the finite-place rational Subspace Theorem.

## Roadmap

At a single date $j$ the first formula is the second
capped by the number of parities read. Distinct observations
need not be independent. In particular all observations after
the stated time in (2) together carry only $o(N)$ bits.
This does not bound the later height of one particular orbit.
