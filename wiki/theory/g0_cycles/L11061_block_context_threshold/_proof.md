---
name: theory/g0_cycles/L11061_block_context_threshold/_proof
desc: "Exact occupancy estimates and an adjacent-Farey invariant certify a finite ordinary-source exclusion without a minimum upper bound."
tags: []
sources: []
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:45:00Z
---

# theory/g0_cycles/L11061_block_context_threshold/_proof

## Ordinary inputs

Use the literal maps
$A(S)=(3^{27}S+265188496472939)/2^{43}$ and
$B(S)=(3^{28}S+660012150190657)/2^{44}$.
For odd J and m B blocks, put
$t=27J+m$, $a=43J+m$, $\Lambda=3^t/2^a<1$,
$G=2^{17}3^{31}$ and $s=\min S_i$ over block boundaries.
The source is primitive, positive and ordinary, so the boundary values
are distinct. Let u be its physical minimum.

[[theory/g0_cycles/L11056_local_context_minimum/_proof|The local-context proof gives $u>2^{375}$ for $J\ge513$ and $u>2^{142}$ for $5\le J<513$]]
without a minimum upper bound. Every boundary has a physical phase
$(S-15)/32\ge u$, so $s\ge32u+15$.
[[theory/g0_cycles/L11057_weighted_context_occupancy/_proof|The occupancy proof gives]]

$$
1-\Lambda\le\frac{4\mu_{\max}}s
\max\left(1,\left(\frac{sH_{J-1}}G\right)^\eta\right),
\quad \mu_{\max}=\frac{660012150190657}{2^{44}}<38,
\quad \eta=\frac1{27\log_2 3}.                         \tag{1}
$$

The complete small base $J=1,3$ is excluded by L11056's direct rational
closure calculation. Only its elementary part is used here.

## A strict small-gap bound

Suppose $J\ge513$ and $t<T_0$, where T_0 is the integer in the claim.
Exact comparisons give $T_0<2^{365}$, $J\le t/27<2^{361}$,
$H_{J-1}<1+\log J<256$, $s>2^{380}$, $G>2^{66}$ and
$\eta<2/85$ from $3^{54}>2^{85}$. The right side of (1) decreases
as a function of s: it is the maximum of a multiple of $s^{-1}$ and a
multiple of $s^{-1+\eta}$. Evaluating at its lower bound gives

$$
1-\Lambda
<152\,2^{-380}(2^{322})^{2/85}
<2^{29/4-380+644/85}<2^{-365},                         \tag{2}
$$

where $152^4<2^{29}$. For $0<x<1/4$,
$-\log_2(1-x)<2x$: use $-\log(1-x)\le x/(1-x)$ and
$\log2>2/3$. Therefore

$$
0<a-t\log_2 3<2^{-364}.                               \tag{3}
$$

The certificate below excludes (3) for every integer $t<T_0$.

For $5\le J<513$, $t<28\cdot513=14364$, $s>2^{147}$ and
$H_{J-1}<8$. The same monotonicity and exact constants give
$1-\Lambda<2^{-137}$ and $0<a-t\log_2 3<2^{-136}$.
The exact enclosure below shows

$$
\frac1{15601}
-14364\left|\frac{24727}{15601}-\log_2 3\right|>2^{-15}.
$$

Since $24727/15601$ is reduced and $0<t<14364<15601$,
$|a-t(24727/15601)|\ge1/15601$ for every integer a. Thus
$|a-t\log_2 3|>2^{-15}$, a contradiction. This handles the entire
small-J range, not a sampled list of periods.

## Exact logarithms and one-sided denominator coverage

For $0<z<1$, the positive series

$$
\log\frac{1+z}{1-z}
=2\sum_{j\ge0}\frac{z^{2j+1}}{2j+1}
$$

has, after N terms, a remainder between zero and
$2z^{2N+1}/((2N+1)(1-z^2))$. Use N=900 at $z=1/3$ and $z=1/2$
for exact rational bounds on $\log2$ and $\log3$. Dividing positive
bounds gives $l<\log_2 3<u$ with $u-l<2^{-1790}$.

Start with adjacent fractions $p_-/q_-=1/1$ and $p_+/q_+=2/1$.
At every step compare their mediant with the entire rational interval
$(l,u)$; failure to decide its side is an error, not an approximate sign.
Replace the endpoint on that side. Adjacency
$p_+q_--p_-q_+=1$ persists.

The invariant needed here is: for every positive denominator
$q<q_-+q_+$, every positive error $p-q\log_2 3$ is at least the
current upper error $p_+-q_+\log_2 3$.
Initially this holds for q=1. When the lower endpoint changes, any
new denominator below the new sum must either lie above the unchanged
upper fraction or between the adjacent endpoints. The latter has
denominator at least their sum; in the former case its denominator is
at least $q_+$, so its error is at least the upper error.
When the upper endpoint changes, its new error is smaller, since the
lower error is negative. Previously covered denominators remain covered.
Every new denominator is at least the new $q_+$; the same argument
using adjacency and its position above the upper fraction applies.
This proves the invariant inductively.

After 1258 exact steps, $q_-+q_+=T_0$, and the upper endpoint satisfies
$p_+-q_+u>2^{-364}$. Thus every smaller denominator has positive
error greater than $2^{-364}$, contradicting (3). The exact endpoints
are retained in the T0_certificate input of the
[circuit-control evidence](../../../research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/_index.md).
The next mediant at denominator T_0 has error below $2^{-364}$;
the driver checks that boundary as well.

## Scope

Ordinary integrality is used in the nonzero integer spacing underlying
the two local minimum bounds and (1). The logarithm enclosure and the
Farey argument are elementary exact calculations. No external minimum
upper estimate or logarithmic-form result is a premise.

The native multiplier-five positive cycles satisfy generic positive-affine
occupancy, but not this literal block data and its physical minimum
congruence. Native negative-forcing cycles lack the positive-offset
assumptions. Absence from the literal antecedent is not a sign or
multiplier separation theorem. The bound is finite and leaves the cofinal
ordinary-source question open.
