---
name: theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals
desc: |
  A parity word can alternate between prescribed
  strings and intervals of different biases.
  The possible loss of terminal entropy is
  determined by the suffix counts and entropies.
tags: []
sources: []
id: L13843
statement: |
  Use binary logs. Fix C>0. Let X=B+MV with B>=0,
  0<=V<2^N and W_N(X) at relative entropy o(N) from
  a product on boundedly many intervals, each prescribed
  or of constant bias in a fixed finite subset of (0,1).
  Write H_s and L_s for the reference entropy and
  log(3) times the mean count in the last s letters.
  Set D_N=L_N+log M, C_N=min(H_N,min_s(H_s+D_N-L_s)).
  For fixed k choose positive integers M,u_i at most
  2^(CN) supported on a fixed finite set of odd primes.
  For disjoint bit windows [j_i,j_i+t_i), 0<=j_i<=CN,
  order by increasing l_i=j_i-log u_i. The joint entropy
  of floor(u_i T^N X/2^j_i) mod 2^t_i equals the minimum
  of C_N, sum t_i and all sum_(r<i) t_r+(D_N-l_i)_+,
  up to o(N). Assume the finite-place rational Subspace
  Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13839, L13840]
created: 2026-12-13T14:25:51Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_proof|_proof]]: Allocate entropy starting from the last
parity. Exclude a minimal dependence among
digit differences before using the final
divisibility and the observed binary intervals.

***

**A prescribed suffix can increase the output range while
contributing no new information. The minimum over cuts in
the parity word accounts for this effect.**

## Statement

Use $T(2x)=x,\ T(2x+1)=3x+2$ on nonnegative integers.
Write $W_n(x)$ for the ordered parities from $x$ through
$T^{n-1}x$, and $J_n(x)$ for their sum. Use binary logs
and entropies, $\theta=\log 3$, and least residues
$[\,\cdot\,]_m$. Fix $C>0$ and a finite set of odd primes
containing three. Let $M\ge1$ be supported on these primes,
$R=\log M\le CN$. Take any integer $B\ge0$ and set
$$
 X=B+MV,\qquad V\in\{0,\ldots,2^N-1\},\qquad Y=T^N X.
$$
Partition the $N$ positions into a bounded number of
consecutive intervals. On each prescribe an arbitrary
string or take independent letters of constant bias from
a fixed finite subset of $(0,1)$. Use the product $\mu$
over all intervals. Suppose
$$
          D(\mathcal L(W_N(X))\Vert\mu)=o(N).
$$
Thus prescribed letters hold almost surely. For $0\le s\le N$
let $H_s$ be the entropy under $\mu$ of the final $s$ letters,
and $L_s$ be $\theta$ times their mean sum under $\mu$. Put
$$
 D_N=L_N+R,\qquad
 C_N=\min\left\{H_N,\min_{0\le s\le N}(H_s+D_N-L_s)\right\}.
                                                               \tag{1}
$$

Fix $k\ge1$. Choose positive integers $u_i$ supported on
the same primes, $\log u_i\le CN$, and disjoint integer
intervals $[j_i,j_i+t_i)$, $0\le j_i\le CN$, $t_i\ge0$.
Order them by increasing $\ell_i=j_i-\log u_i$, breaking
ties arbitrarily. With $r_+=\max(r,0)$, put
$F_i(y)=[\lfloor u_i y/2^{j_i}\rfloor]_{2^{t_i}}$. Then
$$
 \begin{aligned}
 H((F_i(Y))_i)
 &=\min\left\{C_N,\sum_i t_i,\
   \min_i\left(\sum_{v<i}t_v+(D_N-\ell_i)_+\right)\right\}
       +o(N),\\
 H(Y)&=C_N+o(N).
 \end{aligned}                                                 \tag{2}
$$
All parameters and choices of intervals are deterministic.
This holds along every allowed sequence. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## Examples

For one constant bias $p$ this gives
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]] with $C_N=\min(N H_2(p),D_N)$.
For one free interval of length $d$ with that bias,
preceded and followed by fixed strings of counts $m_0,m_1$,
one gets
$$
  D_N=R+\theta(m_0+m_1+pd),\qquad
  C_N=\min\{d H_2(p),R+\theta(m_0+pd)\}.
$$
Indeed $H_s-L_s$ is nonincreasing through prescribed
letters read from the end and affine on each free interval.
The count $m_1$ can move the most informative binary
positions without changing the entropy of the whole site.

## Roadmap

The suffix minimum gives the asserted entropy for the prescribed
and free intervals.
