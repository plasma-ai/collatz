---
name: theory/models_computation/L15057_one_path_in_the_ternary_graph/_proof
desc: |
  Count the images from an earlier row by adjacent
  survivors. A second past would force linear growth.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15057_one_path_in_the_ternary_graph/_proof

***

For [[theory/models_computation/L15057_one_path_in_the_ternary_graph/_index|L15057]]
## Levels above the representative

Remove the rationals. The nearest integer of the successor
is either half the even integer or one of $3a+1,3a+2$ for
an odd $2a+1$. Thus successors are retained. A retained
value below $J$ lies between $1/2$ and $3/4$ and neither
$2y/3$ nor $2y$ has the decision needed to precede $y$.

Each row has one point $t\in J$, which leads to the next
one $Rt=F(t)$. Allow all levels $3^jt$, $j\ge0$, even
when the vertex was omitted. The level changes by at most
one and zero is absorbing. Use the invariant law
$dt/(t\ln3)$ for the rotation $R$. After allowing all
integer rows and all levels, null sets remain negligible
by countably many smooth changes of coordinate.

Let $B(t)$ be the levels with pasts of all lengths.
These events are measurable, and the tree of predecessors
is finitely branching. Thus every such level has an infinite
past, has a predecessor in $B(R^{-1}t)$ and maps to $B(Rt)$.

## Two counts

Every level in $B(t)\cap[0,N]$ is an image after $s$ steps
of some level at most $N+s$ above $R^{-s}t$. The distinct
images number at most one plus the number of adjacent pairs
with distinct images. At earlier level $j$ the lower point
has density $1/(y\ln3)$ on $3^jJ$. Cover by intervals of
length $2^s$ with total length at most $3^j|J|+2^s$.
For fixed $s$ the limsup as $j$ grows of the chance of
distinct images is $O(1/\sqrt{s})$ by L15056 with $h=1$,
using the maximum density. Sum and divide by $N$, then let
$N$ and next $s$ tend to infinity. This gives
$\mathbb E\#(B(t)\cap[0,N])=o(N)$.

By L15055 all levels eventually reach zero almost surely.
If a positive level has an infinite past on a
set of positive measure, take the last step before reaching
zero. By invariance and a countable union over levels and
times, level one belongs to $B$ and goes to zero with some
probability $\delta>0$. Trace level zero back $N$ rows
using only levels in $B$. Each level traced in $B$ has a
predecessor in the preceding $B$. Distinct targets have
disjoint predecessors, and zero is always present. Each occurrence of the event
adds at least one to the count, giving an expected
$1+N\delta$ or more at levels at most $N$. This contradicts
the first count.
