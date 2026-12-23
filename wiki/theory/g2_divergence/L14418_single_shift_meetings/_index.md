---
name: theory/g2_divergence/L14418_single_shift_meetings
desc: |
  A meeting after adding exactly 6^n detects an extra cycle
  with zero odd allowance. With distinct departures, unbounded
  dates at a fixed allowance detect escape. On an escaping
  path, sampled meeting fractions have summable suprema over
  odd count differences but a positive lower limit at each one.
tags: []
sources: []
id: L14418
statement: |
  On positive integers let T(2x)=x, T(2x+1)=3x+2, J_h count
  odd departures before shortcut date h, S be odd return and
  F_h(x)=2^h T^h(x)/3^(J_h(x)). For integers n>=3, q>=0 a
  witness consists of positive integers d,y,m with d<2^n,
  T^(2n)d>2, m<=4n, 3dy<4(d+6^n), T^m y=T^n(d+6^n)
  and J_m(y)<=K+q for K=n+J_n(d). It is simple if the first
  n departures of d are distinct. A witness at q=0 for any
  one n forces a positive cycle outside {1,2}, and such a
  cycle gives witnesses at q=0 for all sufficiently large n.
  Every simple witness has J_m(y)>K and gives an odd v>=3 and
  K<=L<=m with T^L v=T^n d, J_L(v)=K and F_L(v)<3(3/2)^q.
  No simple witness exists for q<=10 and n>=128. Simple witnesses
  at unbounded n for fixed q force escape from some odd v<3(3/2)^q.
  If a positive escape exists, some fixed q gives simple witnesses
  for all sufficiently large n with min_(0<=h<=n) T^h d tending
  to infinity. All positive starts reach one iff for each fixed
  q there are arbitrarily large n without any witness. Under
  convergence every fixed q eventually has no witnesses.
  For an escaping odd b prime to three, d=S^i b with i>=0
  and n>=1, let A_n(d) be the fraction of integers t in
  3^(3n)<t<=2*3^(3n) for which
  X=d+6^n t admits positive integers y,m with 3 not dividing y,
  3dy<4X, T^m y=T^n X and m<=4n. Then the sum over integers s
  of sup_(i>=0, i+s>=1) A_(i+s)(S^i b) is at most
  5 sum_(v>2^24, v odd) v^(-2), yet for every fixed s
  liminf_(i->infinity) A_(i+s)(S^i b)>0. Both bounds persist
  on the even indices i. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889]
created: 2026-12-23T03:03:45Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14418_single_shift_meetings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14418_single_shift_meetings/_proof|_proof]]: Remove a shift from the final odd departures of the incoming
path. Bound the corrected size of the projected start, and
insert a bounded number of halvings for the converse. In a
finite sample, count first crossings separately for each
projected start and assign it one odd count difference.

[[theory/g2_divergence/L14418_single_shift_meetings/evidence/_index|evidence/]]: Check the range at allowance ten and the shortcut images
at step 128 of all positive starts through 172.

***

**A single shift separates two ways of missing one.** An extra
cycle permits a meeting with no extra odd steps beyond the count
set by the shift. Escape permits a fixed allowance at every late
date with distinct departures on the original path.

## Statement

On positive integers take $T(2x)=x$ and $T(2x+1)=3x+2$.
Let $J_h(x)$ count odd $T^i x$ for $0\le i<h$, and put
$$
 F_h(x)=\frac{2^h T^h x}{3^{J_h(x)}} .
$$
Escape means tending to infinity. For integers $n\ge3$, $q\ge0$,
a **witness** consists of positive integers $d,y,m$ satisfying
$$
 d<2^n,\qquad T^{2n}d>2,\qquad 1\le m\le4n,\qquad
 3dy<4(d+6^n),
$$
$$
 T^m y=T^n(d+6^n),\qquad J_m(y)\le K+q,\qquad K=n+J_n(d).
$$
Call the witness **simple** if $d,Td,\ldots,T^{n-1}d$ are
distinct. Both starts may be even or divisible by three.

**(1) Cycles.** A witness with $q=0$ at even one $n$ forces a
positive cycle outside $\{1,2\}$. Such a cycle gives witnesses
with $q=0$ at every sufficiently large $n$.

**(2) Escape.** Every simple witness satisfies $J_m(y)>K$ and
gives an odd $v\ge3$ and an integer $K\le L\le m$ with
$$
 T^L v=T^n d,\qquad J_L(v)=K,\qquad
 v\le F_L(v)<3(3/2)^q.
$$
There is no simple witness with $q\le10$ and $n\ge128$.
Simple witnesses at unbounded dates for one fixed $q$ force
escape from some such $v$. Conversely, if any positive start
escapes, one fixed $q$ gives simple witnesses for all sufficiently
large $n$ with $\min_{0\le h\le n} T^h d\to\infty$.

**(3) Convergence.** All positive starts reach one if and only if
for every fixed $q$ there are arbitrarily large $n$ without any
witness. Under convergence each fixed $q$ in fact gives no
witness at any sufficiently large $n$.

**Corollary on moving starts.** Let $S$ send an odd positive
integer to its next odd site. Fix an escaping odd $b$ prime to
three. For $d=S^i b$, $i\ge0$, and $n\ge1$, use instead
$$
 X=d+6^n t,\qquad 3^{3n}<t\le2\cdot3^{3n}.
$$
Write $A_n(d)$ for the fraction of integers $t$ in this interval
admitting positive integers $y,m$ with
$$
 3\nmid y,\qquad 3dy<4X,\qquad T^m y=T^n X,\qquad m\le4n .
$$
This sample imposes no size cap on $d$ and no separate odd
count cap on $y$. A diagonal fixes $s=n-i$. Then
$$
 \sum_{s\in\mathbb Z}\ \sup_{\substack{i\ge0\\i+s\ge1}}
 A_{i+s}(S^i b)
 \ \le\ 5\sum_{\substack{v>2^{24}\\v\ {\rm odd}}}v^{-2},
 \qquad
 \liminf_{i\to\infty}A_{i+s}(S^i b)>0
 \quad(s\in\mathbb Z).
$$
Both conclusions persist on the even indices $i=2j$, with
diagonals $n-2j$. In particular this covers the block starts
of an infinite word in $110,101$ from such a $b$, since each
block takes two odd returns.

## What it says

Each witness test is finite because the size inequality bounds
$y$ once $n,d$ are fixed. A simple witness gives a bounded start
$v$ reaching the unshifted endpoint. In the sample, every such
projected start has just one odd count difference from $b$ at
their meetings. This fixes a single diagonal. The sum of the
successive fractions on each fixed diagonal diverges on escape.

## What it does not give

The exclusion at allowance ten concerns only simple witnesses.
The sampled lower bounds depend on the diagonal and do not imply
success at $t=1$. The tests give no general absence theorem and
settle neither escape nor additional cycles.

## Comparison with related results

[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_index|L14042]]
detects escape through zero in a union of ternary displacement
classes. Here the displacement at the start is exactly $6^n$,
and the same test without simplicity detects cycles at $q=0$.

[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
sums powers of natural densities for minimizing starts or
restricted dates. [[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_index|L14067]]
and [[theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_index|L14068]]
sample least representatives after copied parities.
Here a finite interval of multipliers $t$ gives exact counts of
congruence classes, with the starting point moving along any
escaping odd orbit prime to three. Unlike the prescribed words
with unrestricted arrival times in
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]],
both tests here limit the arrival time to $4n$. The restriction to even
indices applies to the hypothetical paths in
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-block exclusion question L9960]]
after skipping an initial block if necessary.

## Standing

Proved at tier 0. The arguments come from working proofs of
shifted meetings and of bounds on moving starts. Two readers
(Astra) per argument, separate from the writers and this card's
author, examined the projections and the respective converse
constructions. The card's author derived both tests and the
diagonal estimates in the
[[theory/g2_divergence/L14418_single_shift_meetings/_proof|proof]].
No independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
at tier 0 supplies the product bound $F_h(x)/x<29/20$ for
distinct odd departures above one. Its
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|small odd input calculation after the second cut]]
gives convergence below $2^{24}$ for the diagonal sum.
These estimates are used as inputs. The other claims serve
only for comparison.

## How to verify

Check the shift removed at the last $K$ odd departures and the
bounded choice of the number of initial halvings in the escape
construction. In the corollary, check the precision at first
crossing and the unique difference of odd counts for each $v$.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14418_single_shift_meetings/evidence/main.py
~~~

The [[theory/g2_divergence/L14418_single_shift_meetings/evidence/_index|finite check]]
covers only the small projected range for (2).

## Roadmap

To deduce convergence from (3), exclude all witnesses at
arbitrarily large dates for each fixed allowance. The diagonal
bound alone allows many successes on repeated samples of one
odd count difference.
