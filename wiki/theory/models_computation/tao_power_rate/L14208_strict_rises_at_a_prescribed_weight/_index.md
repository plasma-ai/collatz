---
name: theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight
desc: |
  Optimize the split between a path into one fixed unit and
  its actual future. On escape the increments rise in every
  sufficiently late interval of a fixed multiplicative length.
  Their count also bounds the largest forward loss from below
  when rises are sparse.
tags: []
sources: []
id: L14208
statement: |
  Use Sx=(3x+1)/2^(g(x)), g(x)=v_2(3x+1), on positive odd x.
  Fix v>1 coprime to six and a real t>0. Score a departure
  from x by ln(1+1/(3x)). Let P_a be the maximum score
  summed over the first a departures from a unit u with
  S^a u=v, allowing earlier visits. Units are positive
  integers coprime to six. Write z_i=S^i v and Q_b for the
  sum of the first b scores from v. Empty sums are zero.
  For each n>=0 choose any split a_n+b_n=n into
  nonnegative integers maximizing P_a+t Q_b, with value F_n.
  Let lambda_n=F_n-F_(n-1)>0 for n>=1. With ln^+ the positive
  part of ln, put e_j=ln^+(lambda_(j+1)/lambda_j). Count j
  in [1,N] with e_j>0 by K_N and put V_N=sum_(j=1)^N e_j.
  On escape (no repeat from v), some C=C(v,t)>1 gives such
  a j in every sufficiently late [M,CM]. For integers N>=1 and
  0<=A<=N/8 put k=K_N-K_A, B_N=max_(0<=n<=N/4) b_n,
  D_N=max_(0<=i<=j<=B_N) ln(z_i/z_j),
  E_(A,N)=max_(A<j<=N) e_j, U_N=min(D_N,E_(0,N)).
  On escape, uniformly over winning splits,
  1+B_N >> N/(1+k) and
  1+k >> (ln^+(N/(1+A+min(D_N,E_(A,N)))))^2.
  The sum over 1<=j<=floor(log_2 N) of
  1+ln^+(2^j/(1+U_(2^j))) is O(1+K_N).
  Constants may depend on v,t. At t=2 the count is bounded
  if v reaches one and grows linearly if v enters another
  cycle. Separately, V_N(2)+V_N(5/2) is bounded if v reaches
  one and is at least c(v) ln ln N for some c(v)>0 and all
  large N otherwise. [map: positive odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L13809, L13828]
created: 2026-12-22T23:06:51Z
updated: 2026-12-23T02:08:49Z
---

# theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight/_proof|_proof]]: Compare optimal splits at two dates, then use valuations
at two and three to limit nearly equal increments. Bound
overlaps of the first passages and cover even departures
in shortcut time. Compare two weights at a common gap.

***

**On an escaping orbit, choose the mark and the positive weight
in advance. The increments of the optimal score must rise at
least logarithmically often.**

## Statement

On positive integers take $T(2x)=x$, $T(2x+1)=3x+2$. On odd
inputs put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$. A unit is
a positive integer coprime to six. Fix a unit $v>1$ and a real
weight $t>0$. Write $z_i=S^i v$ and $d(x)=\ln(1+1/(3x))$. Put
$$
 P_a=\max_{\substack{u\ \mathrm{unit}\\ S^a u=v}}
           \sum_{i=0}^{a-1}d(S^i u),\qquad
 Q_b=\sum_{i=0}^{b-1}d(z_i).
$$
Allow earlier visits to $v$. The incoming path can change with
$a$. The forward path is fixed. Empty sums vanish. For each
$n\ge0$ choose any maximizing pair $(a_n,b_n)$ in
$$
 F_n(t)=\max_{a+b=n}\big(P_a+tQ_b\big)
$$
over nonnegative integers. Call the increment
$\lambda_n=F_n-F_{n-1}>0$ the price at date $n\ge1$. Write
$\ln^+x=\max(0,\ln x)$ and
$$
 e_j=\ln^+(\lambda_{j+1}/\lambda_j),\qquad
 K_N=\#\{1\le j\le N\mid e_j>0\},\qquad V_N=\sum_{j=1}^N e_j.
$$
A rise at $N$ uses the price at $N+1$. Suppress $t$ when fixed.

Suppose $v$ escapes, meaning that the $z_i$ are distinct.
For some $C=C(v,t)>1$ every sufficiently late $[M,CM]$
contains a rise. In particular $K_N\gg_{v,t}\ln N$.

For integers $N\ge1$ and $0\le A\le N/8$ put
$$
 \begin{aligned}
 k&=K_N-K_A, & B_N&=\max_{0\le n\le N/4}b_n,\\
 D_N&=\max_{0\le i\le j\le B_N}\ln(z_i/z_j),
 & E_{A,N}&=\max_{A<j\le N} e_j .
 \end{aligned}
$$
Then on escape, uniformly in $A$ and the chosen pairs,
$$
 1+B_N\gg_{v,t}\frac{N}{1+k},\qquad
 1+k\gg_{v,t}
 \left(\ln^+\frac{N}{1+A+\min(D_N,E_{A,N})}\right)^2 .          \tag{1}
$$
Moreover with $U_X=\min(D_X,E_{0,X})$,
$$
 \sum_{j=1}^{\lfloor\log_2 N\rfloor}
 \left(1+\ln^+\frac{2^j}{1+U_{2^j}}\right)
                 \ll_{v,t}1+K_N.                               \tag{2}
$$

At $t=2$ the count $K_N$ is bounded if $v$ reaches one and
grows linearly if $v$ enters any other cycle, including after
a transient.

**Separate comparison of rise sizes.** For a unit $v>1$,
$V_N(2)+V_N(5/2)$ is bounded if $v$ reaches one. Otherwise
$$
                  V_N(2)+V_N(5/2)\gg_v\ln\ln N                  \tag{3}
$$
for all large $N$. This compares two weights at the same mark.

## What it says

If $K_N=o((\ln N)^2)$ along a sequence on escape, then both
$D_N$ and $E_{0,N}$ are at least $N^{1-o(1)}$ there by (1).
The first quantity measures a fall on the actual orbit, even
though the incoming optimizers can change at every date.

## What it does not give

The lower bounds leave open both escape and additional cycles.
Equation (3) supplies no individual lower bound of that order
for a prescribed weight on escape. The constants for the count
do not control weights varying with the horizon.

## Comparison

[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the duration of the incoming optimizer.
[[theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections/_index|L14167]]
studies the reciprocal optimum at a fixed target.
[[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168]]
combines adjacent ratios over targets. Here the comparison
varies how many of the $n$ returns occur on each side of one
fixed $v$. The forward indices can move backwards as $n$ grows.

## Standing

Proved, tier 0, recorded by Plasma AI. The weighted optimization,
valuation tests, exchange argument for real weights, interruption
argument and forward loss estimates are joint work of Plasma AI,
as is the comparison at a common forward gap. A separate Astra
reader checked the source arguments independently of this
presentation, including the displacement restrictions, overlapping
intervals and first passages. The
[[theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight/_proof|proof]]
derives the bounds from the two inputs below, used at tier 0
without rederiving their proofs. No formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828, Finite comparisons and Two labels for each source]]
supplies the incoming optima, small unit predecessors and a uniform
score bound on paths of distinct sites.
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809 (1)]]
bounds the number of short interruptions needed to cover even
departures in a shortcut prefix. It enters the squared estimate
in (1) and hence (2).

## How to verify

Check the two displaced ends in the exchange and the precision
needed to turn approximate integer equalities into exact ones.
In (1) exclude the landing pair from the preceding range bound.
Charge shortcut duration once per span of first crossings.
For (3) check that both weights pass the same skipped index.

## Roadmap

Since every positive integer reaches a unit, full convergence
is equivalent to $\liminf K_N(2)/\ln N=0$ for each unit $v>1$.
A subsequence may depend on $v$. The proof here gives no
such upper estimate.
