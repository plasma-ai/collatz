---
name: theory/g1_tower/L14489_sharp_twin_anchor_cost
desc: |
  A sharp lower bound on deep arrival mass between
  anchors for the reflected map. The exact maximum odd
  count in a range of masses gives violations of the
  rate 41A>17O at every depth drop of at least three.
tags: []
sources: []
id: L14489
statement: |
  On positive integers use T(x)=(3x-1)/2 for odd x and
  x/2 for even x. Take an eventually periodic orbit avoiding
  1. Write v(x)=v2(x-1), Phi(x)=x^24 2^(15v(x)). Keep
  dates j with x_j odd where 3v(x_j)-2j is at least
  every later score at an odd site,
  through the first maximum of Phi on those dates. Anchors
  attain the suffix minimum of Phi on the retained dates.
  For anchors s<q with D=v(x_s)-v(x_q)>0, let O count odd
  departures in [s,q) and A sum the arrival depths at even
  departures there whose arrival depth is at least two.
  Then 3A>=5D+3 and 24(2-log2 3)O<24A+9D-24, so
  A>1+40(2-log2 3)O/49. For every pair of integers D>=1,
  5D+3<=3A<=5D+7, the maximum O is the floor of
  (24A+9D-24)/(24(2-log2 3)). Infinitely many starts
  entering the cycle of five attain it with consecutive
  anchors. The coefficient of O is sharp and at every
  D>=3 some examples have 41A<=17O. [map: reflected T]
status: proved
tier: 0
depends_on: [L380]
created: 2026-12-23T04:53:14Z
updated: 2026-12-23T06:31:56Z
---

# theory/g1_tower/L14489_sharp_twin_anchor_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14489_sharp_twin_anchor_cost/_proof|_proof]]: The second date forces a deep arrival before the next
anchor. A prescribed parity prefix ending in a long odd
run attains the resulting integer upper bound.

[[theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence/_index|evidence/]]: Check all ten optimal counts through depth drop six and
verify consecutive anchors on actual reflected orbits.

***

**On the reflected map the sharp coefficient of the odd
count in the deep arrival bound is $40(2-\log_2 3)/49$.**

## Statement

Take an eventually periodic positive orbit avoiding one
under $T(x)=(3x-1)/2$ for odd $x$ and $x/2$ for even $x$.
Write $v(x)=v_2(x-1)$ and $\Phi(x)=x^{24}2^{15v(x)}$.
Keep odd dates $j$ (dates with $x_j$ odd) where
$3v(x_j)-2j$ is at least every later odd score.
Stop the list at its first maximum of $\Phi$.
Anchors are the dates attaining the suffix minimum of
$\Phi$ in this list.

For anchors $s<q$ put $D=v(x_s)-v(x_q)>0$.
Count odd departures $O$ in $[s,q)$ and sum the arrival
depths of at least two from even departures there to get $A$.
With $b=24(2-\log_2 3)$ we have
$$
 3A\ge5D+3,\qquad bO<24A+9D-24,\qquad
 A>1+\frac{40(2-\log_2 3)}{49}O.
$$
For every integer pair $D\ge1$, $5D+3\le3A\le5D+7$,
the maximum possible $O$ is $\lfloor(24A+9D-24)/b\rfloor$.
Infinitely many orbits entering the cycle of five attain
this value with consecutive anchors, even requiring the
segment minimum to exceed any prescribed bound.

## What it says

The coefficient of $O$ cannot increase, even for arbitrarily
large drops. The construction violates $41A>17O$ for every
pair in the stated range with $D\ge4$, and for $A=7$ at
$D=3$. These examples have one deep arrival and no arrivals
of depth zero.

## What it does not give

The construction concerns $3x-1$. It gives no corresponding
violation for $3x+1$ and no assertion of an optimal count
outside the stated mass range.

## What was on file and what is new

[[theory/g1_tower/L380_theorem_nd/_index|L380]] records
the rate through $D=2$ and a violation at $D=3$.
The [[research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner/_index|question for larger drops]]
asks what additional conditions on arrival would force $41A>17O$.
The examples rule out any lower bound on the drop alone.

**The search behind "new".** The ledger, L380, its
anchor tests and the research page on twin depth drops
were searched on 2026-12-23 for the twin rate, the corner
and anchor pairs. This is a corpus comparison only.

## Standing

Proved at tier 0. Theorem 4 of the working notes on L380
supplies the reflected parity construction and its limiting
ratio. The card author read those notes, derived the exact
range and optimum and checked the examples. A separate reader
checked the construction against the notes and independently
recomputed all ten floors and consecutive anchor pairs.
L380 supplies the reflected anchor definitions only. The
proof derives all needed inequalities directly.

## How to verify

In the [proof](_proof.md) check the strict score comparison
at the second date, the tie at the later anchor and the
limiting potential ratios. The [integer examples](evidence/_index.md)
attain the optima for the first six drops.

## Roadmap

Determine the maximum when the mass lies above this range
and may be split across several arrivals.
