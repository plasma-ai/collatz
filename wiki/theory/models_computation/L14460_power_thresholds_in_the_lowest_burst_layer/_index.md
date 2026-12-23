---
name: theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer
desc: |
  For transport within the lowest burst layer, the resolvent
  on v^(-p) diverges at every active target through p=33/125.
  A ternary average rules out a uniform bound through the root
  of 3^(p-1)=4^p-1. A uniform bound holds from p=109/400.
tags: []
sources: []
id: L14460
statement: |
  For odd n>0 put pi(n)=(k+s,v) if n+1=2^k 3^s v with
  gcd(v,6)=1. On S={v>1 integral with gcd(v,6)=1} let
  (Af)(u) sum f(v) over v in S with pi(oddpart(3v-1))=(1,u).
  Write b_p(v)=v^(-p), R_p(u)=u^p sum_{t>=0}(A^t b_p)(u)
  and lambda(p)=3^(p-1)/(4^p-1) for p>0. For N>=1 the
  mean of R_p(1+6a) over 1<=a<=3^N exceeds
  sum_{t=0}^N lambda(p)^t even when R_p is truncated at N.
  Hence sup_S R_p is infinite for 0<p<=p_* where lambda(p_*)=1
  and 57/214<p_*<109/400. For 0<p<=33/125, R_p(u) is infinite
  for every u in S congruent to 1 modulo 6. For p>=109/400,
  R_p(u)<=175000 on S. [map: positive burst quotient]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:43:04Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/_proof|_proof]]: Average the weights of chains of predecessors over complete
ternary residue systems. Compare two finite vectors with the
exact transfer using v below and v minus one above.

[[theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence/_index|evidence/]]: Verify two integer vectors at every lift modulo 177147
and bracket the lower endpoint of the root interval.

***

**For stays in the lowest burst layer, a uniform bound on the
accumulated weight fails through an explicit root and holds
less than $0.00615$ above it.**

## Statement

For positive odd $n$, write $n+1=2^k3^s v$ with $\gcd(v,6)=1$
and put $\pi(n)=(k+s,v)$. Restrict the quotient to the states
$(1,v)$ with $v\in S=\{v\in\mathbb Z:v>1,\ \gcd(v,6)=1\}$.
For $u\in S$ put
$$
 (Af)(u)=\sum_{\substack{v\in S\\
   \pi(\operatorname{oddpart}(3v-1))=(1,u)}} f(v).
$$
Here oddpart divides out every factor of two. For real $p>0$ let
$b_p(v)=v^{-p}$ and $R_{p,N}(u)=u^p\sum_{t=0}^N(A^t b_p)(u)$.
Write $R_p$ for its increasing limit and
$\lambda(p)=3^{p-1}/(4^p-1)$. Then for every integer $N\ge1$,
$$
 3^{-N}\sum_{a=1}^{3^N}R_{p,N}(1+6a)>
       \sum_{t=0}^N\lambda(p)^t.
$$
In particular $\sup_{u\in S}R_p(u)=\infty$ for $0<p\le p_*$,
where $p_*$ is the unique positive solution of $\lambda(p_*)=1$
and $57/214<p_*<109/400$.

For $0<p\le33/125$, every $u\in S$ congruent to one modulo six
has $R_p(u)=\infty$. For $p\ge109/400$ every $u\in S$ has
$R_p(u)\le175000$.

## What it says

For any nonnegative input $g\le G b_p$, the last bound gives
$\sum_{t\ge0}A^t g\le175000 G b_p$. In the other direction the
average tests a complete finite set of residues at each depth.
It shows that the uniform estimate fails even at the root.

## What it does not give

An unbounded average over growing target sets need not give
divergence at a fixed target. Neither critical exponent is
determined here. Inputs from higher layers are omitted. The
smaller exponents need not give square summability.

## What was on file and what is new

[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|L5131]]
gives the stronger constant $46$ at $p=3/5$. The new estimates
cover smaller exponents and bound the range of possible thresholds.
The [[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|sourced occupation problem]]
also requires control of returns after leaving this layer.

**The search behind "new".** The ledger and standing table, the
lowest layer proof and the sourced occupation pages were checked
for L5131, burst quotient, lowest layer, restricted resolvent
and the root near $0.26635$. This is a corpus comparison.

## Standing

Proved at tier 0. The averaging argument, powers and two integer
vectors come from working notes on lowest layer transport. A
separate mathematical reader of those notes reported checking the
residue classes and both vectors. The report does not identify the
model or establish independence from the writer. That reading was
separate from this card. The card author derived the residue average
and vector bounds, used the shifted weight $(u-1)^{-p}$ to obtain
the stated constant and checked every lift. No claim or numerical
input from outside the proof and its attached evidence is needed.

## How to verify

Check the two opposite weight comparisons and the role of the
zero rows in the [proof](_proof.md). The [integer checks](evidence/_index.md)
cover all lifts of both vectors and the lower bound for the root.

## Roadmap

Determine whether the finite residue average gives the actual
threshold for a uniform bound. A separate question is whether
the same threshold governs divergence at every active target.
