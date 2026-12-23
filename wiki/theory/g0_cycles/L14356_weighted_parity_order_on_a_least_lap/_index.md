---
name: theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap
desc: |
  On a positive shortcut cycle the reduced denominator of the
  odd fraction divides the recurrence order of the infinite
  weighted parity sequence. A translated interval bound gives
  a power lower bound on this order in terms of the least period.
tags: []
sources: []
id: L14356
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. Suppose
  x_i=T^i x_0 is periodic from i=0 with least period q.
  Put p_i=x_i mod 2, J_i=sum_(0<=j<i) p_j, k=J_q, and
  k/q=a/b in lowest terms with b>0. For f_i=p_i 3^(-J_(i+1))
  let d be the least degree of a nonzero real polynomial
  Q with sum_(j=0)^d Q_j f_(i+j)=0 for every i>=0, where Q_j
  is its coefficient of degree j. Then b divides d and b<=d<=q.
  In particular d=q when gcd(k,q)=1. Under the finite-place
  rational Subspace Theorem and the integer vector checks of
  L13886 as used in L14043, uniformly over these cycles,
  q << d log_2(2d) b^0.907 and
  d >> (q/log_2(2q))^(1/1.907).
  The implied constants are ineffective. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14043]
created: 2026-12-23T00:41:59Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap/_proof|_proof]]: The shift determinant gives divisibility. Conjugate roots give
a short positive average of the normalized sequences. Bound the
sum of their maxima by residue and count cycle sites on each
geometric level using translated intervals.

***

**A positive cycle whose odd count and shortcut period are coprime
requires weighted parity recurrence order equal to its least period.**
A power lower bound holds without coprimality under the interval
estimate below.

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let
$x_i=T^i x_0$ be periodic from date zero with least period $q$.
Write
$$
 p_i=x_i\bmod 2,\qquad J_i=\sum_{0\le j<i}p_j,\qquad
 k=J_q,\qquad \frac kq=\frac ab,\qquad b>0,\quad\gcd(a,b)=1 .
$$
Consider the infinite sequence $f_i=p_i3^{-J_{i+1}}$.
Its order $d$ is the least degree of a nonzero real polynomial
$Q(X)=\sum_{j=0}^d Q_j X^j$ satisfying
$$
                   \sum_{j=0}^d Q_j f_{i+j}=0
                   \qquad\text{for every }i\ge0.
$$
Then
$$
                  b\mid d,\qquad b\le d\le q .                 \tag{1}
$$
In particular $\gcd(k,q)=1$ forces $d=q$.

Assume the finite-place rational Subspace Theorem and the
integer vector bounds checked in L13886 as used by L14043.
Uniformly over all such cycles,
$$
 q\ll d\log_2(2d)\,b^{0.907},
 \qquad d\gg\left(\frac{q}{\log_2(2q)}\right)^{1/1.907}.        \tag{2}
$$
The implied constants are absolute and ineffective.

## What it says

A lap contributes $k$ odd departures, so $f_{i+q}=3^{-k}f_i$.
The order measures how far this rule can be shortened.
For the cycle $1,2$ the order is two by (1). If $\gcd(k,q)$
is large, (1) alone gives only $d\ge q/\gcd(k,q)$ as a lower
bound. The second estimate in (2) uses the distinct integer
sites of the lap and works uniformly in this common divisor.

## What it does not give

The recurrence must hold along the infinite weighted sequence.
A fit on one finite list of digits need not continue. The estimate
does not force a low order, exclude an additional cycle or test
an escaping orbit.

## What was on file and what is new

[[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_index|L14094]]
gives a sufficient length of a finite recurrence for cycle entry.
Its conclusion holds automatically at a cyclic start.
[[theory/g0_cycles/L1072_hankel_literal_half_fold/_index|L1072]]
and [[theory/g0_cycles/L1073_hankel_conductor_prime_image/_index|L1073]]
study a matrix built from the halving sums of an even number
of odd returns. Here the period is measured in shortcuts and
the minimal recurrence order bounds the length of a cycle
already known to close.

The occupation estimate in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
counts sites below a cutoff. The intervals used in (2) can lie
arbitrarily far from zero relative to their lengths.

**The search behind "new".** On 2026-12-23 the search covered
the ledger, theory and research pages and library cards for
weighted parities, weighted digits, weighted order, recurrence
order near cycle or lap, and $3^{-J_{i+1}}$. This was a corpus
comparison without an outside literature search or a priority
assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The result comes from
working arguments on recurrences for weighted parities. Two
Astra readers independent of the writers and the card author
checked the shift determinant, the conjugate roots, the averages
on short laps and the translated count. The card author derived
the [proof](_proof.md) from the definitions and the input below.
These readings confer no verification tier.

**Dependency roles.**
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043, Occupation]]
bounds the number of cycle sites in any interval of $V$ consecutive
integers by $O(V^{0.907})$. This tier 0 input is used only in (2).
Its image estimate uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three, recorded in the library as claims
checked, and the pair and four-point checks of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]].
The image estimate is used without rederivation and the integer
checks are taken as inputs.

## How to verify

First verify that the two weighted sequences in the proof have
the same roots as the digit sequence. Check the factor of two
in the count of distinct powers of those roots. The averages
may wrap around the lap repeatedly. Only the final count of
integer sites is restricted to a single lap. No new computation
is required.

## Roadmap

The order bounds are complete under the stated hypotheses.
An incompatible upper bound on the order of every extra cycle
would be needed to exclude them by this argument.
