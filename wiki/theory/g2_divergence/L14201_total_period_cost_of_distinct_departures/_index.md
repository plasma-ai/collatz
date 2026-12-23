---
name: theory/g2_divergence/L14201_total_period_cost_of_distinct_departures
desc: |
  The initial binary height and the sum of periods of a fixed
  number of pieces bound the length of a parity word on distinct
  positive inputs. The periods can grow and the odd fractions can
  change across pieces. The estimate leaves escape open.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L14201
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Write theta=log_2 3
  and let W be the parities of x_i=T^i x for 0<=i<L. For each integer
  r>=1 let P_r(W) be the minimum sum of periods over partitions of
  W into at most r nonempty consecutive pieces. A period of a piece
  of length l is an integer p in [1,l] for which any two letters p
  places apart in the piece agree. Put C_1=theta and C_r=3 theta/(1+theta)
  for r>=2. Use the finite-place rational Subspace Theorem for r>=2.
  For every integer r>=1 and real epsilon>0 there is an integer
  L_0>=1 such that for every integer L>=L_0 and positive integer
  x with x_0,...,x_(L-1) pairwise distinct, allowing x_L to repeat,
  L<=log_2 x+C_r P_r(W)+epsilon L. For each fixed r the coefficient
  one on log_2 x cannot be decreased. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:02:37Z
updated: 2026-12-22T23:06:04Z
---

# theory/g2_divergence/L14201_total_period_cost_of_distinct_departures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_proof|_proof]]: Use the repeated summands estimate above a height cutoff.
Compare two departures one period apart near a low value
to bound the discarded length and the next starting height.

***

**If the starting height falls short of the word length by a
fixed positive fraction, the sum of periods must grow at least
linearly for any fixed bound on the number of pieces.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and put
$x_i=T^i x$. For $L\ge1$ take the word $W$ of the parities of
$x_0,\ldots,x_{L-1}$. Require these $L$ departures to be pairwise
distinct. The output $x_L$ may repeat an earlier value.

A piece of length $\ell$ has period $p$, $1\le p\le\ell$, if
letters at distance $p$ agree whenever both lie in the piece.
The last copy may be incomplete. Let $P_r(W)$ be the minimum
sum of the chosen periods over partitions of $W$ into at most
$r$ nonempty consecutive pieces. Count a period separately in
each piece that uses it. Put
$$
 \theta=\log_2 3,\qquad C_1=\theta,\qquad
 C_r=\frac{3\theta}{1+\theta}\quad(r\ge2).
$$

Use the finite-place rational Subspace Theorem for $r\ge2$.
For every fixed integer $r\ge1$, uniformly over these segments,
$$
                 L\le\log_2 x+C_rP_r(W)+o_r(L).                \tag{1}
$$
For each $\epsilon>0$ the error can be taken to be $\epsilon L$
once $L\ge L_0(r,\epsilon)$. The coefficient one on $\log_2 x$
is best possible for each fixed $r$.

## What it says

When $P_r(W)=o(L)$, the start must have at least $(1-o(1))L$
bits of height. More generally, on one fixed escaping orbit let
$W_t$ record the departures at $t,\ldots,2t-1$. Since
$T(y)+1\le(3/2)(y+1)$, we have
$\log_2 x_t\le(\theta-1)t+\log_2(x+1)$. All departures on an
escape are distinct, so (1) gives
$$
            \liminf_{t\to\infty}\frac{P_r(W_t)}t
                    \ge\frac{2-\theta}{C_r}.
$$

## What it does not give

The threshold for several pieces is ineffective. The proof
gives no uniform error for growing $r$ and no optimality claim
for $C_r$. Repeated laps of one cycle cannot supply arbitrarily
long segments of distinct departures.

## What was on file and what is new

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
and [[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
bound counts of distinct factors. A period proportional to $L$
can itself contain many different short factors.
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]]
bounds interruptions when the periodic stretches have the same
fraction of ones per period. The disjoint rises in
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|L14152]]
can be numerous even at period one, since each $111$ in the
all-ones word is a minimal rise.

Here the fraction of ones may change from piece to piece. On
stretches where every height stays large, the repeated summands
estimate already lets us count identical words once. The new
step is to bound the length discarded at low departures and
the heights at all restarts by the same period sum, even for
periods proportional to $L$.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
The result comes from a working argument on periodic pieces
and a refinement of the cost for a period with positive log
multiplier. A reader (Astra) distinct from the authors of
the argument and this card checked the refinement, the
restart estimates and uniformity. The
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_proof|proof]]
derives the word costs, the bounds at low departures and their
uniform combination. It uses the repeated summands proposition
as stated, without rederiving it. No formal verification is claimed.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]],
checked in the library at statement level, supplies separation
for fixed rational forms at $\infty,2,3$. It enters (1) through
`prop_repeated_summands` in
`paper/parts/p07_machinery/separation_lemmas.tex`, which counts
each rational generator once across its occurrences. The
one-piece bound and the example are elementary. The other
claims above serve only for comparison.

## How to verify

Check the cost of a length-$d$ word with $v$ ones before
grouping copies. At a low departure check which of the two
positions one period away is still a departure. Add the end
height of every discarded interval before summing over pieces.
Keep the height cutoff fixed until after the limit in $L$.

## Roadmap

To exclude escape this way, one would need a conflicting upper
bound for $P_r(W_t)$ on the same windows of a fixed escape.
No such bound is known here.
