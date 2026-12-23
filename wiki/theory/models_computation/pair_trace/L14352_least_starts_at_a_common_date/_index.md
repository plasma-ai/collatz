---
name: theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date
desc: |
  Keep the least start at each endpoint after t shortcuts.
  One block of 2^t starts determines the exact logarithmic
  correction to their reciprocal sum for any growing cutoff.
  The corrected limit vanishes exactly under full convergence.
tags: []
sources: []
id: L14352
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. For integers
  t>=0 let J_t(x) count odd departures before t and let E_t
  contain the least positive start per T^t endpoint, regardless
  of odd count. For integer B>=1 put M(t,B)=sum 1/x over
  x in E_t with 2<x<=B. Set N=2^t, let S_t count distinct
  (T^t x,J_t(x)) for 1<=x<=N and put delta_t=(2S_t+1)/(3N).
  (1) For every integer b>=0 the number of distinct T^t images
  of 1 through 3bN is b(2S_t+1). For t>=1 and B>=N,
  abs(M(t,B)-M(t,N)-delta_t ln(B/N))<=6 delta_t.
  (2) The sum L of 1/x over x>2 belonging to every E_t is finite.
  As t and B both tend to infinity at arbitrary relative rates,
  M(t,B)-delta_t ln B tends to L. Thus M(t,B) tends to L iff
  delta_t ln B tends to zero. The uncorrected sum tends to
  infinity if t=o(ln ln B). It tends to L for t=3n and
  B=8^(n+floor((15/14)^n)) as integers n tend to infinity.
  (3) L=0 iff every positive integer reaches one.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:40:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_proof|_proof]]: Count endpoint and odd-count pairs in blocks of 2^t starts.
Lowering the count removes repetitions in three blocks at a
time. A parity moment controls the reciprocal mass in the
first block, and partial summation handles the rest.

***

**One binary block determines the logarithmic correction for all
larger cutoffs.** After subtraction, the reciprocal mass tends to
the contribution of starts that never meet a smaller input at the
same date.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_t(x)$
count odd $T^i x$ for $0\le i<t$. For integers $t\ge0$ put
$$
 E_t=\{x\ge1:T^t x\ne T^t y\text{ for all integers }1\le y<x\},
 \qquad M(t,B)=\sum_{\substack{x\in E_t\\2<x\le B}}\frac1x
$$
for integer $B\ge1$. Membership in $E_t$ ignores the odd counts.
Define
$$
 N=2^t,\qquad S_t=\#\{(T^t x,J_t(x)):1\le x\le N\},
 \qquad \delta_t=\frac{2S_t+1}{3N}.
$$
All intervals of starts contain integers only. For every integer
$b\ge0$, including the empty interval,
$$
                 \#T^t([1,3bN])=b(2S_t+1).                    \tag{1}
$$
Thus $E_t$ has natural density $\delta_t$. For $t\ge1$ and $B\ge N$,
$$
 \left|M(t,B)-M(t,N)-\delta_t\ln(B/N)\right|\le6\delta_t.       \tag{2}
$$

Write $E_\infty=\bigcap_{t\ge0}E_t$. As $t,B\to\infty$ at any
relative rates,
$$
 M(t,B)-\delta_t\ln B\longrightarrow
 L=\sum_{\substack{x\in E_\infty\\x>2}}\frac1x<\infty.          \tag{3}
$$
The equality $L=0$ holds exactly when every positive integer
reaches one.

## What it says

Along any such sequence of dates and cutoffs, $M(t,B)\to L$
exactly when $\delta_t\ln B\to0$. The uncorrected mass diverges
to infinity if $t=o(\ln\ln B)$. It tends to $L$ for
$$
              t=3n,\qquad B=8^{n+\lfloor(15/14)^n\rfloor}
$$
as integers $n\to\infty$. Here the observation time grows only
logarithmically in the bit length of the largest start.

## What it does not give

Counting images gives no individual deadline for reaching one.
The count in (1) does not identify the small starts retained at
each date. A single least start missing one would contribute its
reciprocal to $L$.

## Comparison

[[theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_index|L7781]]
gives periodicity of the largest odd count at each endpoint.
Section 1 of
[[theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_proof|L14109]]
shows that all smaller counts are possible there. Here we keep
the cutoff on the original starts during the reduction of the
count. This gives (1) even for the first three blocks.

[[theory/g2_divergence/L14057_product_at_the_shortcut_clock/_index|L14057]]
minimizes $3^{J_t(x)}(x+s)$ at each endpoint for a shift $s$.
[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
ranks endpoint probabilities. The statistic in (3) assigns just
the reciprocal of the least start to each endpoint, omitting
starts one and two.

## Standing

Author-recorded at tier 0. The statement and proof come from
working arguments on permanent least starts and short observation
times. Two Astra readers independent of the writers and of the
card author checked the count, the subtraction and the joint
limit. The card author derived all three here. No independent
verification record is filed.

**Dependency roles.** The proof derives the count reduction and
the bounds on the reciprocal sums directly. The cited results
serve only for comparison.

## How to verify

In the [[theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_proof|proof]],
check that reducing the odd count keeps an endpoint within the
larger cutoff. Keep both boundary terms in partial summation.
For $B<2^t$ use the bound at the earlier date for each shell.

## Roadmap

It would suffice to show $M(t,2^t)\to0$ along an unbounded
sequence of dates. Equation (3) identifies that limit but does
not determine its value.
