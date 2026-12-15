---
name: theory/g0_cycles/L13889_distinct_odd_product
desc: |
  A meeting at equal time with starting ratio between 3/2 and 2
  characterizes cycle sites without fixing the odd counts.
  The product over distinct odd departures above one is below 29/20.
tags: []
sources: []
id: L13889
statement: |
  On positive integers let T(2v)=v and T(2v+1)=3v+2.
  If all odd inputs among x,T(x),...,T^(t-1)(x) are distinct
  and greater than one then the product of 1+1/(3u) over
  these odd inputs u is less than 29/20. The endpoint is excluded.
  For 3/2 <= y/x <= 2, whenever T^t(x) and T^t(y) are both off
  cycles, the larger exceeds 30/29 times the smaller.
  For either ratio interval [3/2,2] or [29/20,60/29], w is cyclic
  iff there exist positive integers x,y with y/x in the interval
  and an integer t>=0 with T^t(x)=T^t(y)=w. Such a first meeting
  occurs at w iff w is cyclic and w=2 or 8 modulo 9.
  For any cyclic w, any two infinite arithmetic progressions of
  positive integers and any nonempty open interval of positive
  ratios, every sufficiently large t admits such a meeting at w
  with x and y in the respective progressions and y/x in the open
  interval. The two odd counts can be fixed independently of t.
  For w=2 or 8 modulo 9 the meetings can be required to be first.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T10:15:41Z
updated: 2026-12-15T10:17:09Z
---

# theory/g0_cycles/L13889_distinct_odd_product

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13889_distinct_odd_product/_proof|_proof]]: Use minimum inverse durations to count distinct odd inputs.
Separate the two path products, then construct inverse words
in prescribed progressions at a cycle.

[[theory/g0_cycles/L13889_distinct_odd_product/evidence/_index|evidence/]]: Check a drop on the middle interval, the small products, the inverse
duration grid and the rational comparisons.

***

**Two starts with ratio between $3/2$ and $2$ can meet at equal
time only on a cycle.** The two paths can take different numbers
of odd steps.

## Statement

On positive integers let $T(2v)=v$ and $T(2v+1)=3v+2$. A meeting
at $w$ at time $t$ means $T^t x=T^t y=w$ for positive integers
$x,y$ and an integer $t\ge0$. It is first if $T^i x\ne T^i y$
for all $0\le i<t$. A site is cyclic if some positive iterate
returns to it.

For either closed interval $[3/2,2]$ or $[29/20,60/29]$ the following hold.

* A site $w$ admits a meeting with $y/x$ in the interval if and
  only if it is cyclic.
* It admits a first meeting with $y/x$ in the interval if and
  only if it is cyclic and $w\equiv2,8\pmod9$.

For $3/2\le y/x\le2$, whenever both images at the same time are
off cycles, the larger exceeds $30/29$ times the smaller.

### Choosing the starts on a cycle

Fix any cyclic $w$, two infinite arithmetic progressions of positive
integers and any nonempty open interval $I\subset(0,\infty)$. At
each sufficiently large time there is a meeting at $w$ with $x,y$
in the respective progressions and $y/x\in I$. The numbers of odd
departures on the two paths can be fixed once for all these times.
For $w\equiv2,8\pmod9$ the meetings can be required to be first.

### Product estimate

On any finite shortcut path $x_0,\ldots,x_t$ whose odd departures
are distinct and greater than one,
$$
 \prod_{\substack{0\le i<t\\x_i\ {\rm odd}}}
 \left(1+\frac{1}{3x_i}\right)<\frac{29}{20}.
$$
The initial site counts if it is odd and $t>0$. The endpoint
$x_t$ is excluded and unrestricted. The empty product equals one.

## What it says

Off cycles the quotient of the two correction products lies
strictly between $20/29$ and $29/20$. At a meeting the starting
ratio is this quotient times a power of three. The bound leaves
a gap between successive possible ranges.

## What it does not give

The two starts may change with the meeting time. This does not
produce a partner for a prescribed start or exclude an additional cycle.

## What was on file and what is new

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_index|L13885]]
uses the bound $39/20$ for a meeting with equal odd counts.
The estimate here uses minimum inverse durations and a larger
finite descent calculation. It allows unrestricted counts in the
stated ratio interval. The first-meeting restriction comes from
the two possible parents. The construction in prescribed
progressions uses only integer arithmetic and irrational rotation.

## Standing

Tier 0. The product estimate uses finite integer calculations and
rational inequalities. No external verification range is assumed.

## How to verify

Check the inverse duration recurrence at each ternary depth, the
discard of the last sites before counting distinct images, and the
split at each first small odd departure. Run the
[[theory/g0_cycles/L13889_distinct_odd_product/evidence/_index|full evidence]].
For the converse check the congruences for the final odd position
and the distinct parents at time $t-1$.

## Roadmap

The [[theory/g0_cycles/L13889_distinct_odd_product/_proof|proof]]
bounds the product, applies it to meetings and constructs inverse
paths to a cyclic site.
