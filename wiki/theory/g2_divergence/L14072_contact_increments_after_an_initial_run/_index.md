---
name: theory/g2_divergence/L14072_contact_increments_after_an_initial_run
desc: |
  Bound the increase in contact probability after an initial
  run of ones, one zero and further ones. Average uniformly
  over the run length at growing trit precision.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
id: L14072
statement: |
  Let a,A,n,d be positive integers with A>=4 and a starting
  with 1^A 0 1^n in shortcut parities. Use the unrestricted
  contact densities of L14035 and set Delta=e_{A+1+n,d}(a)
  minus e_{A+2,d}(a). Then 0<=Delta<=min(1,(3/4)(9/4)^(d-A)).
  Fix C>=0. The supremum D_A(C) of Delta over a,n,d with
  d<=A+C exceeds any fixed positive threshold only on a set
  of A of upper Banach density zero. Under Wu and Wang (2014),
  Theorem 1, the mean of D_A(C) on any interval of M>=2
  consecutive A>=4 is O((3/2)^C M^(-1/5.117)), uniformly in C.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14035]
created: 2026-12-17T18:35:48Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14072_contact_increments_after_an_initial_run

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14072_contact_increments_after_an_initial_run/_proof|_proof]]: Count signed offsets and inverse words, then group the offsets by their size.

***

## Statement

Let $T$ halve even inputs and send odd $x$ to $(3x+1)/2$.
Use binary logs. Fix positive integers $a,A,n,d$ with $A\ge4$.
The first $A+1+n$ departure parities of $a$ must be $1^A01^n$.
For $t\ge0$, sample $x=a+2^t3^d N$ by natural density in
$N\ge1$. Write $e_{t,d}(a)$ for the probability that some
positive $y<x$ reaches $T^t x$ at any nonnegative date.

The increment after the first one following the zero satisfies
$$
 0\le\Delta=e_{A+1+n,d}(a)-e_{A+2,d}(a)
       \le\min\{1,\tfrac34(9/4)^{d-A}\}.
$$
For real $C\ge0$ let $D_A(C)$ be the supremum of $\Delta$ over
all such $a,n,d$ with $d\le A+C$. For fixed $C$ and each
$\eta>0$ the set of $A$ with $D_A(C)>\eta$ has upper Banach
density zero. Its proportion in intervals of length $M$ tends
to zero uniformly in the location as $M\to\infty$. Infinitely
many such $A$ would imply that a fixed positive odd integer
escapes. If the continuation length $n$ is bounded, the
increment tends to zero uniformly in this range as $A$ grows.

In addition, assume Wu and Wang (2014), Theorem 1. For any
interval $I$ of $M\ge2$ consecutive integers $A\ge4$,
$$
 \frac1M\sum_{A\in I}D_A(C)\ll(3/2)^C M^{-1/5.117}
$$
with a constant independent of $C$ and $I$. Thus even
$C=(\log M)/3$ gives a vanishing mean, since
$\log(3/2)<0.585$ by $3^{1000}<2^{1585}$ and
$0.585\cdot5.117<3$.

## Comparison and scope

The [[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof|signed cut of L13915]]
motivates the proof. Here all smaller positive visitors qualify,
even multiples of three. There is no restriction on their duration
or on the multiplier at the target. The bound concerns only the
increment. Earlier contact can already have probability one.
The mean leaves open individual exceptional lengths and arbitrary
precision.

## Inputs and verification

The [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|density proof of L14035]]
justifies truncating the duration at each fixed date. Only the
power estimate uses [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu and Wang, Theorem 1, page 266]],
an imported bound for linear forms in logarithms.

Check the visitor's last halving before taking its last $A+r$
odd departures. Count legal prefixes through the $d$th odd
inversion before summing the first crossings. For the mean,
sum the charges at fixed offset and delay over $A$ before
summing over all offsets.

## Roadmap

The comparison averages over run lengths. Control of a
prescribed length would require a separate estimate.
