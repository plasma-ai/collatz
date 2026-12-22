---
name: theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities
desc: |
  The joint entropy of future parity intervals
  after revealing some initial letters is given
  by their lengths, the remaining heights and
  a minimum over the cuts of the initial word.
tags: []
sources: []
id: L13844
statement: |
  Use binary logs. Fix C>0. Let X=B+MV with B>=0,
  0<=V<2^N and M a positive integer at most 2^(CN)
  supported on a fixed finite set of odd primes.
  Assume W_N(X) has relative entropy o(N) from a product
  on boundedly many intervals, each prescribed or of
  constant bias in a fixed finite subset of (0,1).
  Reveal the letters Z in boundedly many initial intervals.
  Write L_s for log(3) times the reference mean count
  in the last s letters, H_s for the reference entropy
  of just the unrevealed letters there. Put Y=T^N X,
  D_N=L_N+log M, C_N=min(H_N,min_s(H_s+D_N-L_s)),
  beta=1-log(3)/2. For fixed k disjoint future intervals
  [j_i,j_i+t_i) in time order from Y the joint entropy
  of their parities given Z is the minimum of C_N,
  sum t_i and all sum_(v<i) t_v+(D_N-beta j_i)_+,
  up to o(N). Assume the finite-place rational Subspace
  Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13841, L13843]
created: 2026-12-13T14:27:49Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_proof|_proof]]: Use the binary readings at the actual restart
counts. A bounded number of restarts covers
all but a small fraction of the available
height. Finally condition on the given letters.

***

**Revealing intervals of the first word subtracts their
reference entropy at every cut. The predicted heights
still use the counts of all letters.**

## Statement

Take the shortcut map, $X=B+MV$, the reference product
$\mu$ on the initial word $W_N(X)$ and all hypotheses of
[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_index|L13843]]. Thus the initial word has relative entropy
$o(N)$ from a product on a bounded number of prescribed
or constant bias intervals. Use binary logs and put
$\theta=\log 3,\ \beta=1-\theta/2,\ Y=T^N X$.

Let $Z$ consist of the letters on a deterministic union
of a bounded number of intervals within the first $N$
positions, possibly empty. At every cut $s$ use
$$
 \begin{aligned}
 L_s&=\theta\, E_\mu[\text{number of ones in the last }s
                         \text{ positions}],\\
 H_s&=H_\mu(\text{unrevealed letters in the last }s
                         \text{ positions}),\\
 D_N&=L_N+\log M,\qquad
 C_N=\min\left\{H_N,\min_{0\le s\le N}(H_s+D_N-L_s)\right\}.
 \end{aligned}
$$
Take any fixed number of disjoint intervals
$[j_i,j_i+t_i)$ of nonnegative integer dates in time order.
Then
$$
 \begin{aligned}
 H\big((W_{t_i}(T^{j_i}Y))_i\mid Z\big)
 &=\min\left\{C_N,\sum_i t_i,\
       \min_i\left(\sum_{v<i}t_v+(D_N-\beta j_i)_+\right)\right\}
          +o(N),\\
 H(T^jY\mid Z)&=\min\{C_N,(D_N-\beta j)_+\}+o(N),\qquad j\ge0.
 \end{aligned}                                                 \tag{1}
$$
For the joint entropy including $Z$ add
$H_\mu(W_N)-H_N$ to the right side up to $o(N)$.
The dates and lengths are deterministic with no upper bound.

Suppose the value of $C_N$ **before** revealing $Z$ has
positive lower limit after division by $N$. Then uniformly
through $0\le j\le D_N/\beta$ on the actual input,
$$
 \begin{aligned}
 J_j(Y)&=j/2+o_{\Pr}(N),\\
 \log(1+T^jY)&=D_N-\beta j+\log(1+B/(M2^N))+o_{\Pr}(N).
 \end{aligned}                                                 \tag{2}
$$
Here the maximum errors divided by $N$ tend to zero in
probability. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## What the conditioning allows

For an initially constant bias $p$, reveal everything
except a single interval of length $d$ beginning after
$r$ letters. This gives
$$
              C_N=\min\{dH_2(p),\log M+\theta p(r+d)\}.
$$
The entropy in (1) is averaged over the actual revealed
letters. For a particular prescription of those letters,
use the reference product with that prescription if the
remaining relative entropy condition holds. In that case
the prescribed counts enter $L_s$ at their actual values.

## Roadmap

The conditional entropy formula is proved under the stated
relative entropy assumption.
