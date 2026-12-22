---
name: theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives
desc: |
  Sample least representatives on copies of a minimizing escape
  and allow smaller visitors to arrive at any date.
tags: []
sources: []
id: L14067
statement: |
  Suppose a positive shortcut escape exists. Choose a fixed
  escape a minimizing F=lim T^i(x) 2^i/3^J_i(x) over escapes,
  J counting odd departures, along good cuts k of L14065
  with bad probabilities tending to zero. Copy k bits and
  sample the critical nonnegative continuation of length m
  as there, optionally pinned through C sqrt(m) for fixed C.
  Take x the least positive representative of the word.
  For some kappa>0, k<=kappa n with n=k+m and each fixed
  integer B>=1, conditional on x=a modulo 3^B, the limiting
  upper probability that any smaller positive start ever
  reaches T^n x is at most the sum of (F(a)/F(p))^2 over
  escaping p with F(p)/F(a)=2^s/3^B for some integer s.
  The bounds are summable in B. Assume the finite-place
  rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13841, L13842, L14065, L14066]
created: 2026-12-17T17:33:38Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_proof|_proof]]: Count short inverse branches, intermediate residues and long surviving visitors.

***

Take the shortcut map $T$, halving even inputs and taking
$(3x+1)/2$ at odd ones. Write $\theta=\log_2 3$ and
$\alpha=1/\theta$. With $J_i$ counting odd departures before
time $i$, write $G_i=3^{J_i}2^{-i}$ and $F_i=T^i/G_i$.
Suppose a positive escape exists. Fix $C>0$. Use one fixed
escape $a$ minimizing $F=\lim F_i$ over escapes and a sequence
$k\to\infty$ on it for which the bad probabilities in
[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_index|L14065]] tend to zero
uniformly for this $C$. Such a choice exists by that result.

Put $n=k+m$. Copy the first $k$ parities of $a$, then append
$m$ independent bits of bias $\alpha$ conditioned to have
nonnegative log gain (number of ones times $\theta$ minus elapsed
time) throughout the appended word. Optionally pin the final
log gain at any attainable $0\le z\le C\sqrt m$. Let $x$ be
the least positive start giving these $n$ parities. The first
bit is one because an even escape decreases $F$ after one step.
Thus $0<x<2^n$.

There is $\kappa>0$ such that for $k\le\kappa n$ and every fixed integer
$B\ge1$, conditional on $x=a\bmod3^B$, the probability of any
contact through date $n$ by any positive smaller start at any
date satisfies
$$
 \limsup\Pr(\text{contact}\mid x=a\bmod3^B)
 \le \sum_{p\in\mathcal P_B} (F(a)/F(p))^2,
 \qquad \mathcal P_B=\{p>0\text{ escaping}:F(p)/F(a)=2^s3^{-B},
                                     \ s\in\mathbb Z\}.
$$
Here contact means $T^n x=T^t w$ for some $0<w<x$ at **any**
nonnegative date $t$. This includes every earlier contact by
continuing the two paths.

The right sides are summable in $B$. Consequently for every
fixed tolerance one may choose a fixed $B$ so that the
conditional survival probability is eventually within that
tolerance of one. This gives a positive fraction without
conditioning on the trits. The result concerns a sampled
continuation. It gives no probability law for the actual future
of $a$. Assume the finite-place rational Subspace Theorem.

## Roadmap

The estimate concerns sampled continuations. A law for the
actual future of the minimizing path does not follow.
