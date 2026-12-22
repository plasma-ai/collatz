---
name: theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps
desc: |
  A signed reciprocal sum at two odd counts separates escape
  from entry into additional cycles. Each fixed start forces
  a positive jump near its own odd count at every late date.
tags: []
sources: []
id: L14039
statement: |
  On the positive shortcut T let J_n(x) count odd departures.
  Put S_n(j)=sum_{1<=x<=2^n,J_n(x)=j} (2(T^n x mod 2)-1)/x,
  Q_n(j)=S_n(j)-S_n(j+1), alpha=log_3 2 and d=ln(4/3).
  At j=ceil(alpha n), S_n(j) tends to d times escape density.
  Subtracting this term from S_n(ceil(3n/5)) gives a limit
  of d times the basin density of all additional cycles.
  Bounded integer shifts of either index preserve the limits.
  For each fixed x some R,delta>0 give max Q_n(j)>=delta
  on |j-J_n(x)|<=R at every sufficiently late date.
  Restrict to j>=3n/5 and put G=3^j/2^n. On G>=n an escape
  forces a positive lower bound on the maximum outside a set
  of dates with finite reciprocal sum. On G<=exp(-sqrt(n))
  an extra cycle forces one at every sufficiently late date.
  In the absence of the respective fate the sum of absolute
  jumps in its range tends to zero. For any K distinct dates
  replace G>=n by G>=K^(1/H_2(alpha)), with H_2 binary entropy.
  A miss forces a uniform positive jump in the two ranges together
  on all but o(K) of these dates. For h=H_2(alpha) every escape
  has O(B^h/(ln B)^(3/2)) sites through B>=2, hence a finite
  sum of the inverse h-th powers of its sites. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13897]
created: 2026-12-17T08:55:17Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|_proof]]: Split the inverse branches and group the resulting signed weights first by count and then by component.

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_n(x)$
count odd departures before date $n$. For every integer $j$ put
$$
 S_n(j)=\sum_{\substack{1\le x\le2^n\\J_n(x)=j}}
              \frac{2(T^n x\bmod2)-1}{x},
 \qquad Q_n(j)=S_n(j)-S_n(j+1).
$$
Write $\rho_\infty$ for the natural density of starts that never
repeat and $\rho_*$ for that of starts eventually entering a cycle
other than $\{1,2\}$. Both exist by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].

## Two counts and a moving jump

Let $\alpha=\log_3 2$, $d=\ln(4/3)$, $a_n=\lceil3n/5\rceil$ and
$t_n=\lceil\alpha n\rceil$. Then
$$
 S_n(t_n)\longrightarrow d\rho_\infty,\qquad
 S_n(a_n)-S_n(t_n)\longrightarrow d\rho_* .
$$
Both limits hold under arbitrary bounded integer shifts of either
index. In particular the jumps at those two indices tend to zero.

For each fixed positive integer $x$ there are $R<\infty$ and
$\delta>0$ such that at every sufficiently late date
$$
                  \max_{|j-J_n(x)|\le R} Q_n(j)\ge\delta .
$$
This holds even for ordinary hits. On the ordinary basin the center
is $n/2+O_x(1)$.

## Separate tests for the two possible failures

For $a_n\le j\le n$ put $G=3^j/2^n$. Use the two ranges
$$
 I_n=\{j:G\ge n\},\qquad B_n=\{j:G\le\exp(-\sqrt n)\}
$$
within these counts. An escape forces $\max_{j\in I_n} Q_n(j)$
to be bounded below by a positive constant outside a set of dates
of finite reciprocal sum. An additional cycle forces the same on
$B_n$ at every sufficiently late date. In the absence of the
respective fate, the sum of $|Q_n(j)|$ in that range tends to zero.

Thus every positive integer reaches one exactly when there exists
a set of dates $\mathcal N$ with $\sum_{n\in\mathcal N}1/n=\infty$
on which
$$
             \max_{j\in I_n\cup B_n}\max(0,Q_n(j))\longrightarrow0 .
$$
Use zero for the maximum over an empty set. The needed upper
estimate is open.

## Arbitrary sets of dates

Put $h=H_2(\alpha)$, where $H_2$ denotes binary entropy. For each
$K$ choose any $K$ distinct positive dates. In the maximum above
replace $G\ge n$ by $G\ge K^{1/h}$. If every positive start reaches
one, these maxima exceed any fixed positive tolerance on only
$O(1)$ dates. Otherwise they exceed some fixed positive tolerance
on $K-o(K)$ dates. Both bounds are uniform over the chosen sets.

Thus a zero lower limit of the medians for even one choice of sets
is equivalent to convergence. The same test works with $K^{1/h}$
replaced by any fixed function $F(K)\ge1$ satisfying
$F(K)=o((K(\ln K)^{3/2})^{1/h})$. The upper estimate required for
convergence remains open.

## Summability at the entropy exponent

On every escape $x_n=T^n x$ the number of sites through $B\ge2$
is $O(B^h/(\ln B)^{3/2})$, so $\sum_{n\ge0}x_n^{-h}<\infty$.
The exceptional dates for the lower bound in $I_n$ may therefore
be taken to have finite sum of $n^{-h}$.

[Proof](_proof.md)

## Roadmap

The summability estimate leaves open the upper bounds on the
signed sums required by the convergence tests.
