---
name: theory/g2_divergence/L14344_factor_counts_without_a_growth_rate
desc: |
  On a fixed escape, count distinct parity factors wholly inside
  the first and second windows of N steps. Explicit linear bounds
  hold without a limiting odd frequency. They also bound prediction
  dimension at fixed total loss.
tags: []
sources: []
id: L14344
statement: |
  Assume the finite-place rational Subspace Theorem. Use T(2v)=v,
  T(2v+1)=3v+2 and fix a positive integer x with T^i x tending to
  infinity. Put theta=log_2 3 and a=theta-1. For each positive
  integer N let V be the parities of T^i x in [0,N) or [N,2N),
  with (b,e)=(0,1) or (a,0) respectively. Count distinct length-k
  factors wholly in V by p_V(k). For fixed 0<lambda<1 write
  P=liminf_(N->infinity) p_V(floor(lambda N))/N.
  Either P=1-lambda or for some integer m>=1,
  P>=g_m lambda and (1+m theta)P>=1-b+g_m lambda,
  where g_m=((m-1)theta+e)/a. Thus eventually p_V(floor(N/10))
  exceeds 0.4418 N in the first window and p_V(floor(N/17))
  exceeds 0.1593 N in the second.
  For a finite word V let D_E(V) be the least complex dimension
  admitting an initial density matrix, fixed positive effects
  M_0+M_1=I and fixed quantum channels U_0,U_1, all chosen per
  word. At bit w the state rho incurs loss 1-tr(M_w rho) and
  becomes U_w(rho), with no external clock. Total loss is at most E.
  For any word and 1<=k<=|V|, D_E(V)>=p_V(k)-4kE.
  On the stated windows, for every fixed real E>=0 and integer j>=1,
  liminf_(N->infinity) D_E(V)/N >=
  (1-b)(j theta+e-4aE)/(theta(1+j(j theta+e))).
  This gives a positive bound for each fixed E by choosing j.
  At E=1 eventually D_1(V) exceeds 0.1236 N and 0.0414 N
  respectively. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:41:40Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14344_factor_counts_without_a_growth_rate

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_proof|_proof]]: Cut earliest copies of short words and bound their cost on
each interval of positive limiting log height. Count low
starting positions by parity residues. Decode distinct factors
with one sequence of binary tests.

***

**Even if the odd frequency oscillates, a fixed escape must produce
linearly many different long parity words inside each of two windows.**

## Statement

Assume the finite-place rational Subspace Theorem. Take
$T(2v)=v$, $T(2v+1)=3v+2$ and a fixed positive integer $x$ with
$x_i=T^i x\to\infty$. Put $\theta=\log_2 3$ and $a=\theta-1$.
For each positive integer $N$ let $V$ be the parities of $x_i$
for $i\in[0,N)$ or for $i\in[N,2N)$. Set $(b,e)=(0,1)$ in the
first case and $(b,e)=(a,0)$ in the second.

Let $p_V(k)$ count distinct length-$k$ factors wholly inside $V$,
allowing overlaps. For each fixed $0<\lambda<1$ put
$$
 P=\liminf_{N\to\infty}\frac{p_V(\lfloor\lambda N\rfloor)}{N},
 \qquad g_m=\frac{(m-1)\theta+e}{a}.
$$
Either $P=1-\lambda$ or for some integer $m\ge1$,
$$
 P\ge g_m\lambda,\qquad (1+m\theta)P\ge 1-b+g_m\lambda.       \tag{1}
$$
In particular,
$$
 P\ge\min\left\{1-\lambda,\ \lambda+\frac{(1+e)\lambda}{a},\
                  \frac{1-b+e\lambda/a}{1+\theta}\right\}.    \tag{2}
$$
For all sufficiently large $N$ the prefix has more than $0.4418N$
distinct factors of length $\lfloor N/10\rfloor$. The next window
has more than $0.1593N$ of length $\lfloor N/17\rfloor$.

For a finite nonempty binary word $V$, a predictor uses an initial
density matrix, two positive semidefinite effects $M_0+M_1=I$ and
two quantum channels $U_0,U_1$ on the same complex space. A channel
is a completely positive trace-preserving linear map on matrices.
On the actual bit $w$ the state $\rho$ incurs loss
$1-\operatorname{tr}(M_w\rho)$ and becomes $U_w(\rho)$. The rule
can depend on the whole word but is fixed within it, with no external
clock. Let $D_E(V)$ be the least dimension with total loss at most
$E\ge0$. There is always a zero-loss rule with one basis state per
date, effects reading its bit and channels advancing to the next date
cyclically.

For every such word and $1\le k\le |V|$,
$$
                       D_E(V)\ge p_V(k)-4kE .                \tag{3}
$$
This inequality needs no arithmetic hypothesis. On the two escape
windows above, for every fixed $E\ge0$ and integer $j\ge1$,
$$
 \liminf_{N\to\infty}\frac{D_E(V)}{N}
 \ge \frac{(1-b)(j\theta+e-4aE)}{\theta(1+j(j\theta+e))}.     \tag{4}
$$
The right side is positive for sufficiently large fixed $j$.
For $E=1$ the dimensions eventually exceed $0.1236N$ in the
prefix and $0.0414N$ in the second window.

## What it says

In (1), $m$ counts the intervals of positive limiting log height
that reach the factor length at a position where a full factor
still fits. The [[theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_proof|proof]]
applies the height bound separately on each interval. It uses
different factor lengths for (4) and the two numerical examples
of (2).

## What it does not give

The bounds give no effective onset, no linear dimension estimate
for a growing loss budget and no upper estimate on the same orbit.
The count of low inputs uses distinctness and gives no exclusion
of additional cycles.

## What was on file and what is new

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796(2)]]
allows factors to continue beyond the last starting position.
Taking $N-k+1$ starts at $k=\lfloor N/10\rfloor$ gives a lower
limit above $0.3454$ in the prefix. Its small initial height
condition need not hold at date $N$.
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151(2)]]
allows initial height comparable to the factor length and bounds
the segment length in terms of a given complexity bound. Here (1)
gives explicit fractions in both windows.

The cut by first occurrences in
[[theory/g2_divergence/div/L13872_threefold_residence/_proof|the second proof of L13872]]
also applies without confinement. We combine it with the cost of
repeated summands used in L14151. Accounting for the ascents and
descents between high portions, including the final positions
where no factor fits, avoids assuming a growth rate. The comparison
covers the ledger, theory, research and library searches for
proportional lengths, repeated pieces and prediction dimension.

## Standing

Proved, tier 0, subject to the stated theorem. The argument comes
from working notes on parity factors and prediction. Separate
Astra readers checked the component bounds and the decoder
independently of this writeup. No independence from the source
authors is assumed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is imported at the library's checked-statement level. The proof
uses rational forms at infinity, two and three in fixed dimension
to bound repeated pieces while all states are large. It derives
the cutting, counting and prediction arguments directly. The other
cards give comparisons.

## How to verify

Check that restricting the partition at two endpoints keeps the
total length of distinct pieces from increasing. In the product
of local forms verify the order by real size and the fixed number
of coordinates before taking limits. Count only starting positions
through $N-k$. In (3) check that the same measurement tree serves
all factors and that each actual error is used at most $k$ times.

## Roadmap

A contradiction by (1) or (4) would require an incompatible upper
bound along a subsequence for the same fixed escape.
