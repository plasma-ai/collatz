---
name: theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites
desc: |
  A synchronized meeting with starting ratio at least two
  characterizes cycle sites. Before a repeat, the product over
  distinct odd departures greater than one is below 39/20.
tags: []
sources: []
id: L13885
statement: |
  Let T(2v)=v and T(2v+1)=3v+2 on the positive integers.
  Write a_t(x) for the number of odd departures in the first t
  steps. A positive integer w lies on a cycle if and only if
  there are positive integers m,z and an integer t>=0 with
  2m<=z, T^t(m)=T^t(z)=w and a_t(m)=a_t(z). At every cycle
  site the possible ratios z/m are unbounded.
  For any finite path x_0,...,x_t under T, if all odd inputs
  among x_0,...,x_(t-1) are distinct and greater than one,
  the product of 1+1/(3x_i) over these odd inputs is below
  39/20. The endpoint x_t is excluded and unrestricted.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T07:01:37Z
updated: 2026-12-15T07:02:12Z
---

# theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_proof|_proof]]: Bound the product for distinct odd departures by splitting at
the first small input. A repeated lap and a growing sequence
of inverse steps give unbounded ratios on a cycle.

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/_index|evidence/]]: Check the small odd products, the integral grid and the tail comparisons.

***

**Cycle sites are exactly the endpoints of synchronized meetings at a starting ratio of at least two.**

## Statement

On positive integers let $T$ send even $x$ to $x/2$ and odd $x$
to $(3x+1)/2$. Let $a_t(x)$ count odd inputs before time $t$.
A positive integer $w$ lies on a cycle if and only if there exist
positive integers $m,z$ and an integer $t\ge0$ with
$$
 2m\le z,\qquad T^t m=T^t z=w,\qquad a_t(m)=a_t(z).
$$
The meeting need not be the first. On a cycle the possible
ratios $z/m$ are unbounded.

### Product over distinct odd departures

For any finite path $x_0,\ldots,x_t$ of $T$, suppose all the odd
inputs among $x_0,\ldots,x_{t-1}$ are distinct and greater than one.
Then
$$
       \prod_{\substack{0\le i<t\\ x_i\ {\rm odd}}}
                 \left(1+\frac{1}{3x_i}\right)<\frac{39}{20}.
$$
Include the initial site if it is odd and $t>0$. Exclude $x_t$.
The endpoint is unrestricted and can equal one or an earlier site.
The empty product is one.

## What it says

Both paths must take the same number of shortcuts and the same
number of odd steps. In particular a witness for the strict
half-size condition of
[[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_index|L13883]]
can meet only on a cycle.

## What it does not give

This does not force a synchronized partner for a given start.
It does not exclude another cycle. The theorem concerns all
meetings, without classifying first meetings.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
bounds the product on distinct odd departures. Here the explicit
bound below two excludes large ratios off cycles. On a cycle the
inverse construction gives arbitrarily large ratios.

## Standing

Tier 0. The argument uses a finite integer calculation and rational
inequalities. It needs no imported verification range.

## How to verify

Check the endpoint cancellation and the count of odd departures
on the two paths. In the product estimate discard the last inputs
before using distinct images. For the finite integral check the two
word counts at a fixed odd depth. Run the
[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/_index|full evidence]]
for the small inputs, the integral grid and the tail comparisons.

## Roadmap

The [[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_proof|proof]]
first relates meetings to the product and constructs partners on
cycles. The separate product bound applies on any segment with
the stated restrictions.
