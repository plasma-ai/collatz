---
name: theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height
desc: |
  A fair walk stopped at a real height gives a uniform restart.
  After a short delay its orbit agrees with the original orbit
  in both position and cumulative odd count, with the stopped
  count added. The walk need not give the actual parities.
tags: []
sources: []
id: L14129
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Let J_n(x)
  count the odd sites T^i x for 0<=i<n. Put theta=log_2 3.
  There is an absolute c>0 such that for all real X,r with
  v=log_2 X>r>=2 the following coupling exists. The marginal
  law of x is uniform on the positive integers through X.
  The bits xi_1,xi_2,... are independent and fair. Put A_0=0,
  A_i=sum_{j=1}^i xi_j, v_i=v-i+theta A_i and let tau be the
  first i>=0 with v_i<=r. Almost surely tau is finite and
  r-1<v_tau<=r. Given all the bits, x' is uniform on the
  positive integers through 2^(v_tau). Outside a single event
  of probability O_A(r^(-A)) for every A>0 uniformly in v>r>=2,
  (T^n x,J_n(x))=(T^(n-tau) x',A_tau+J_(n-tau)(x'))
  simultaneously for every integer n>=tau+c r^(1/8).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_proof|_proof]]: Couple one parity replacement after a delay at the current
height. Bound the total failure probability by occupation of
unit intervals and the remaining delays by the last height.

***

**A stopped fair walk supplies the time shift, odd count and
size of the interval for a new uniform start.**

## Statement

On the positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
Let $J_n(x)$ count the odd departures at times $0,\ldots,n-1$.
For real $X,r$ with $v=\log_2 X>r\ge2$ let $x$ be uniform on
the integers in $[1,X]$. For independent fair bits $\xi_j$ put
$$
 \theta=\log_2 3,\qquad A_i=\sum_{j=1}^i\xi_j,\qquad
 v_i=v-i+\theta A_i,\qquad
 \tau=\min\{i\ge0:v_i\le r\}.
$$
Almost surely $\tau<\infty$ and $r-1<v_\tau\le r$.

There is an absolute $c>0$ such that for each such $X,r$ one
can couple $x$, the bits and a positive integer $x'$ as follows.
Given all the bits, $x'$ is uniform on the integers in
$[1,2^{v_\tau}]$. Outside a single event of probability
$O_A(r^{-A})$ for every $A>0$, uniformly in $v>r\ge2$,
$$
 (T^n x,J_n(x))=(T^{n-\tau}x',A_\tau+J_{n-\tau}(x'))
 \qquad(n\ge\tau+cr^{1/8})
$$
simultaneously at all integer times in this range.

## What it says

The restart law holds before excluding failures. The error
depends on the cutoff even when the initial height is arbitrarily
far above it.

## What it does not give

The bits need not be the parities of $x$. The assertion allows
a delay after $\tau$ and gives no equality at the crossing itself.

## What was on file and what is new

A search of the ledger and proofs for stopped walks and critical
odd counts found the coupling in L13790, proof (3), for integral
starting heights and large cutoffs. Here the coupling itself is
the claim, with both heights real and the full range $r\ge2$.
For the exact parity law on a complete block of $2^m$ starts see
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras, Theorem 1.2 and Corollary 1.3]].

## Standing

Proved, tier 0. This is `theorem_a_typical_orbit` (1) in
`paper/parts/front_matter/introduction.tex`. The
[proof](_proof.md) derives the coupling from the paper's residue
estimate modulo three and the occupation bound for a fair walk.

## How to verify

Check the endpoints of the odd image, the modulus and length
in the residue estimate, and the conditional law after each
replacement. Sum the failure probabilities under these laws.
Check that all replacements have finished by the stated delay.

## Roadmap

The proof covers all real starting heights and cutoffs in the statement.
