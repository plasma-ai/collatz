---
name: theory/g0_cycles/L14358_crossings_and_long_odd_gaps
desc: |
  For odd spread at most 4096/81, every crossing has a long gap
  among the previous 44 gaps on at least one side. The number of
  crossings is at most six times the number of long gaps, forcing
  coprime periods when all gaps have length one or two.
tags: []
sources: []
id: L14358
statement: |
  On the positive integers take T(2x)=x and T(2x+1)=3x+2.
  In a cycle of least T-period p let q be the number of odd
  sites, m and M the least and greatest odd sites. A gap is
  the number of T-steps between successive odd sites, read
  cyclically. Let r_e count gaps of length e in a least lap
  and r count long gaps, those of length at least three.
  Let N count ordered pairs of odd sites (X,Y) with
  X=2^h Y+k for integers h>=1 and k positive odd, 3k+1<2^h.
  If 81M<=4096m, every such pair has a long gap among the
  44 gaps immediately preceding X or among the 44 immediately
  preceding Y. Also r_e=0 for e>=8 and
    gcd(p,q)-1 <= N <= 5r_3+4r_4+5r_5+5r_6+6r_7 <= 6r.
  In particular if r=0 the odd successor permutes the sites
  ranked by increasing x*2^(-floor(log_2 x)) by translation
  by p modulo q, and gcd(p,q)=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13774
created: 2026-12-23T00:45:42Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14358_crossings_and_long_odd_gaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof|_proof]]: A simultaneous search through two predecessor lists stops within
44 gaps. Charges to a common long gap share a binary residue, five
ternary digits and an interval for relative sizes.

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence/_index|evidence/]]: Exact checks of the eight crossing trees, first descent below
one million and the number of assignments to a long gap.

***

**When the ratio of the odd extremes is at most $4096/81$,
noncoprime periods require long gaps.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. On a cycle
of least period $p$, let $q$ count the odd sites and write $m,M$
for their minimum and maximum. A gap is the number of shortcut
steps from one odd site to the next. Let $r_e$ count gaps of length
$e$ in the lap and $r=\sum_{e\ge3}r_e$. Call these gaps long.

A **crossing** is an ordered pair of odd sites $(X,Y)$ with
$X=2^hY+k$, $h\ge1$ integral, $k$ a positive odd integer and
$3k+1<2^h$. Let $N$ count these pairs. If $81M\le4096m$, then

- Every crossing has a long gap in the 44 gaps immediately before
  $X$ or in the 44 immediately before $Y$, reading cyclically.
- All gaps have length at most seven and
  $\gcd(p,q)-1\le N\le5r_3+4r_4+5r_5+5r_6+6r_7\le6r$.
- If $r=0$ the odd successor acts as translation by $p$ modulo $q$
  on ranks in increasing order of $x2^{-\lfloor\log_2 x\rfloor}$,
  and $\gcd(p,q)=1$.

## What it says

The count covers every crossing, including pairs outside the
shifts used to get the lower bound. Even without checking small
starts, the two lists of preceding gaps give $N\le8r$. The sharper
count requires their residues and relative sizes to agree at a
common long gap.

## What it does not give

The lower bound allows zero crossings for coprime counts.
The argument leaves open cycles with enough long gaps and cycles
of greater spread. The local maxima need not be attained on a lap.

## What was on file and what is new

The [[research/g0_cycles/trace_integrality/source_arithmetic/_index|comparison of balanced shifts and ranks]]
reports $M>9m$ for noncoprime counts. L2643 obtains rank rotation
for $M<8m$. L1068 and L10625 constrain sign changes at shifts
whose mean total is integral. L10633 treats the half-period
crossing and its forced initial gaps. Here a simultaneous search
on both predecessor paths allows the larger spread and bounds
the number of crossings assigned to one gap.

The comparison covers the cycle claims on shifts, rank order and
crossings in the ledger and the cited research page. It makes no
priority claim.

## Standing

Proved at tier 0 by Plasma AI. The argument comes from working
notes on crossings and common gaps. Two independent Astra readers,
distinct from the writers and the card author, checked the
predecessor counts, the common-gap calculation and the minimum
test. The Astra card author derived the [proof](_proof.md) and
recomputed the finite bounds. These readings confer no further
verification tier.

**Dependency roles.**
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
gives the lower bound through nested cells and the rank formula
when there are none. This tier 0 result is used as stated. The
upper bounds on crossing counts are independent of it.

## How to verify

Check the direction of the crossing inequality, the forced forward
gaps and the choice of the $X$ side on ties. Then check that every
actual list of assignments has a common size interval and a binary
residue of largest modulus. The
[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence/_index|finite enumeration]]
covers the eight predecessor trees, both counts per gap and the
first descent test below one million.

## Roadmap

The bound is complete in the stated spread range. Excluding a
second cycle would also require control of coprime periods.
