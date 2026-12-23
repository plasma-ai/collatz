---
name: theory/spine_potential/L14422_radicals_of_split_affine_corrections
desc: |
  Under four-entry abc the log radical of a two-part positive
  split is at least t/3-o(t) for a fixed odd start with sublinear
  endpoint log height. This is sharp for arbitrary splits.
  On an escape with sublinear maximum log height, partitions
  of the actual terms with short overlap cost t+o(t) under
  ordinary abc and L6000.
tags: []
sources: []
id: L14422
statement: |
  Use binary logs, r(a)=log rad(|a|) for nonzero integers,
  with rad the product of distinct prime factors. Fix an odd
  integer n>0, x_i=T^i n for T(2y)=y, T(2y+1)=3y+2, J_i the
  number of odd inputs before i and R=J_t. Split the correction
  2^t x_t - 3^R n = A+B into two positive integers.
  (a) Assume rational four-entry abc. For each integer k>=0
  there exists C_k such that log max_i |a_i| <=
  (3+1/(k+1)) r(a_1 a_2 a_3 a_4)+C_k for every primitive
  integer quadruple of sum zero with no nonempty proper
  zero subsum. Then uniformly over the splits as t tends
  to infinity, r(AB)>=(t+log x_t)/3-r(x_t)-o(t). In particular
  r(AB)>=t/3-o(t) if log x_t=o(t). Unconditionally n=1,
  t=6s, s>=1, admits splits with r(AB)<=t/3+log 6 which
  are not partitions of the correction terms.
  (b) Assume ordinary rational abc as in L13637 and use
  L6000. Suppose x_i tends to infinity. Partition the terms
  2^i 3^(R-J_(i+1)) at odd inputs i<t into nonempty groups
  with sums A,B, placing date zero in A. Let u be the first
  date of B and v=max(u,1+last date of A). Along every
  sequence of t tending to infinity and such partitions with
  max_(0<=i<=t) log x_i=o(t) and v-u=o(t), r(AB)=t+o(t).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13637, L6000]
created: 2026-12-23T03:05:16Z
updated: 2026-12-23T03:18:23Z
---

# theory/spine_potential/L14422_radicals_of_split_affine_corrections

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L14422_radicals_of_split_affine_corrections/_proof|_proof]]: Normalize the four entries and test sharpness on the cycle
of one. For partitions with short overlap, insert a middle
integer and bound the common divisor of two differences
before adding the individual radical bounds.

***

**Four-entry abc gives a sharp conditional bound for arbitrary
positive splits. Keeping the correction terms in nearly chronological
order gives a stronger bound on escapes under ordinary abc.**

## Statement

Let $\log=\log_2$. For a nonzero integer $a$, put
$r(a)=\log\operatorname{rad}(|a|)$, counting each prime once.
Fix an odd positive integer $n$. Write $x_i=T^i n$ for the shortcut
map $T(2y)=y$, $T(2y+1)=3y+2$. Let $J_i$ count odd departures
before $i$ and $R=J_t$. Consider two positive integers $A,B$ with
$$
 A+B=2^t x_t-3^R n
 =\sum_{\substack{0\le i<t\\x_i\ {\rm odd}}}2^i3^{R-J_{i+1}} .
$$

**(a) Arbitrary splits.** Assume the following four-entry abc
inequality over $\mathbb Q$. For every integer $k\ge0$ there is a
constant $C_k$ such that
$$
 \log\max_{1\le i\le4}|a_i|
 \le \left(3+\frac1{k+1}\right)r(a_1 a_2 a_3 a_4)+C_k
$$
for every integer quadruple of common gcd one and sum zero with
no nonempty proper subsum zero. This uses the primitive integer
representative of a rational tuple. There are no exceptional tuples
and no pairwise coprimality requirement.

Then, uniformly over the splits as $t\to\infty$,
$$
 r(AB)\ge\frac{t+\log x_t}{3}-r(x_t)-o(t).
$$
In particular $r(AB)\ge t/3-o(t)$ along any sequence with
$\log x_t=o(t)$. The coefficient $1/3$ is sharp in this class.
Unconditionally, for $n=1$ and every $t=6s$ with integer $s\ge1$,
there is a split with $r(AB)\le t/3+\log 6$ that cannot be
obtained by partitioning the displayed sum.

**(b) Partitions with short overlap.** Use L6000 and assume
ordinary rational abc. The form needed from L13637 is that for
each integer $k\ge0$ there is a constant $C'_k$ such that
$$
 \log c\le\left(1+\frac1{k+1}\right)r(abc)+C'_k
$$
for all positive integers $a+b=c$ with $\gcd(a,b)=1$.
Suppose $x_i\to\infty$. Assign each term in the displayed sum to
one of two nonempty groups with sums $A,B$, placing date zero in
$A$. Write $u$ for the first date assigned to $B$ and $v$ for the
larger of $u$ and one plus the last date assigned to $A$. Along
every sequence of horizons $t\to\infty$ and partitions with
$$
 \max_{0\le i\le t}\log x_i=o(t),\qquad v-u=o(t),
$$
we have
$$
 r(AB)=t+o(t).
$$
This part makes no use of four-entry abc.

## What it says

Every chronological cut into two nonempty groups has $v=u$.
Part (b) allows the groups to overlap in time on an interval of
sublinear length. The assignment can change at every horizon. The two
reduced sums have log radicals $u+o(t)$ and $t-u+o(t)$.
The proof controls the common primes so these estimates add up
to within $o(t)$ bits.

## What it does not give

The cubic split at one leaves sharpness for arbitrary partitions
of the actual terms undecided. Part (b) requires control of
intermediate heights as well as the endpoint. Neither inequality
forces an orbit to produce a split violating it, so neither
excludes escape or an additional cycle.

## What was on file and what is new

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677(c1)]]
conditionally bounds the log height of a primitive relation
linearly in the log radical of the allowed primes. On four
entries with coefficients one its multiplier is $E_{\rm wt}(3,1)$.
Part (a) uses the separate four-entry hypothesis to obtain the
limiting multiplier three in the height bound.
[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703]]
studies prime support of the odd sites of a cycle. Here the
primes belong to two parts of a single affine correction.
Part (b) bounds their overlap by comparing two ratios, one
bounded away from one and one tending to one.

**The search behind "new".** On 2026-12-23 the search covered the
ledger, theory, research and library pages for many-term abc,
four-entry abc, $\operatorname{rad}(AB)$, partitions of the
correction and radical floors. The comparison is with the
results above. No outside literature search was made.

## Standing

Proved at tier 0 as conditional implications with an elementary
example. The statements and arguments come from working notes
on splitting the affine correction. Two Astra readers distinct
from the card author checked the arguments. Independence from
the original writers is not assumed. The card author derived
the primitive bound, the cubic example and the common divisor
estimate, including the short final piece. The four-entry
inequality is an explicit hypothesis here. No proof of either
abc input or independent verification record is supplied.

**Dependency roles.**
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]]
is a provisional tier 0 statement used conditionally for the
two positive triples in part (b). Only a constant for each
fixed tolerance is needed. It does not state the four-entry
hypothesis in part (a).
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at tier 0 bounds the logarithmic correction on distinct segments
and makes its tail tend to zero on the escape in part (b).

## How to verify

Read the [[theory/spine_potential/L14422_radicals_of_split_affine_corrections/_proof|proof]].
Check the common gcd before applying four-entry abc and use
the two extremal valuations to test the cubic split. In part (b)
check the size of the middle integer and why a large common
divisor would force both pieces to be long. The proof uses no
numerical search.

## Roadmap

For interlaced partitions with $v-u$ comparable to $t$, the
middle integer can have a linear log height in the estimate
used here. Bounding the minimum radical in that regime would
test whether the arbitrary-split coefficient is attainable
by genuine partitions.
