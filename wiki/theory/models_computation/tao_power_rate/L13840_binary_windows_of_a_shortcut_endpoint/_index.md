---
name: theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint
desc: |
  A finite collection of disjoint binary
  intervals can be read from different odd
  multiples of the same shortcut endpoint.
  The entropy attains the simultaneous bounds
  from their lengths and the available heights.
tags: []
sources: []
id: L13840
statement: |
  Use binary logs. Fix 0<p<1, C>0 and k.
  Take X=B+MV with B>=0, 0<=V<2^N and W_N(X),
  the first N shortcut parities, at relative entropy
  o(N) from independent bias p. Let M and u_i be
  positive integers at most 2^(CN) supported on a
  fixed finite set of odd primes. Use disjoint
  integer intervals [j_i,j_i+t_i), 0<=j_i<=CN.
  Put Y=T^N X, D_N=p N log 3+log M and
  L_i=j_i-log u_i. Sort by increasing L_i.
  The joint entropy of floor(u_i Y/2^j_i) mod 2^t_i
  equals the minimum of N H_2(p), D_N, sum t_i
  and all sum_(l<i) t_l+(D_N-L_i)_+, up to o(N).
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13839]
created: 2026-12-13T13:30:16Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|_proof]]: Use independent block digits, then bound
the number of lists giving the same readings.
Compare displacements by two rank inequalities
and a second height argument for exact ties.

***

**One can read several binary intervals after different
multiplications. Each interval contributes its full length
until the initial entropy or the remaining height runs out.**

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

Fix $k\ge1$. Take positive integers $u_i$ supported on
the same primes with $\log u_i\le CN$. Choose disjoint
integer intervals $[j_i,j_i+t_i)$ with $0\le j_i\le CN$,
$t_i\ge0$. Define
$$
 L_i=j_i-\log u_i,\qquad
 F_i(y)=\left[\left\lfloor u_i y/2^{j_i}\right\rfloor\right]_{2^{t_i}} .
$$
Order the observations by increasing $L_i$, breaking ties
arbitrarily. Write $r_+=\max(r,0)$. Then
$$
 H((F_i(Y))_{i=1}^k)=
 \min\left\{ C_N,\ \sum_i t_i,\
     \min_i\left(\sum_{\ell<i}t_\ell+(D_N-L_i)_+\right)\right\}
 +o(N).                                                       \tag{1}
$$
All progression parameters, multipliers and windows are
deterministic. This holds along every allowed sequence,
with no upper bound on $B$ or the lengths. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## How to use the order

One may equivalently minimize against $C_N$ the quantities
$$
 \sum_{i\notin S}t_i+\max_{i\in S}(D_N-L_i)_+
$$
over all subsets $S$, with empty maximum zero. Given the
maximum, include every index it allows. This form is
$1$-Lipschitz in the vector of $L_i$ for the sup norm.

## Roadmap

The word law is allowed to have dependence. The
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|numerator replacement]] transfers
the estimate to independent uniform integer digits on a
random set of blocks. Disjointness is in the binary
positions $j_i$ before subtracting the logarithms. No
spacing between the $L_i$ is required.
