---
name: theory/models_computation/tao_power_rate/L14452_pitman_endpoints
desc: |
  For every positive start through (2/sqrt(3))^N the Pitman
  path of the odd count through time N determines the exact
  shortcut state at N. Different starts can give the same path.
  The running minimum of the odd excess stays fixed from N on.
tags: []
sources: []
id: L14452
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers. Write
  J_i(x) for the number of odd departures in the first i steps,
  D_i(x)=2J_i(x)-i, A_i(x)=-min_{0<=j<=i} D_j(x) and
  P_i(x)=D_i(x)+2A_i(x). For every integer N>=1 and positive
  integer x<=(2/sqrt(3))^N, A_i(x)=A_N(x) for every i>=N.
  If x,y in this range have P_i(x)=P_i(y) for 0<=i<=N, then
  T^N x=T^N y and P_i(x)=P_i(y) for all i>=0. If also x!=y,
  the set of h in {1,...,N} with T^(h-1)x and T^(h-1)y of
  different parity is nonempty and its maximum is the least
  t>=0 with T^t x=T^t y. [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:38:21Z
updated: 2026-12-23T03:44:07Z
---

# theory/models_computation/tao_power_rate/L14452_pitman_endpoints

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14452_pitman_endpoints/_proof|_proof]]: The last differing step reaches a strict new low on one walk.
This bounds its state by a geometric sum. Comparing the two
words in the coordinate x+1 bounds the partner. The common
parity suffix then forces equality.

***

**The full Pitman path through time $N$ determines the exact
endpoint for every positive start at most $(2/\sqrt3)^N$.**

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Count
the odd terms among $x,Tx,\ldots,T^{i-1}x$ by $J_i(x)$, with
$J_0(x)=0$. Put
$$
 D_i=2J_i-i,\qquad A_i=-\min_{0\le j\le i}D_j,\qquad
 P_i=D_i+2A_i,\qquad b=2/\sqrt3 .
$$
The observed path is the discrete Pitman transform $P$ of the
excess $D$ of odd over even departures.

Fix an integer $N\ge1$. For every positive integer $x\le b^N$,
$$
                         A_i(x)=A_N(x)\qquad(i\ge N).
$$
For any two such starts $x,y$, equality of $P_i(x),P_i(y)$
for $0\le i\le N$ implies
$$
             T^Nx=T^Ny,\qquad P_i(x)=P_i(y)\quad(i\ge0).
$$
If $x\ne y$ in this implication, at least one of the first $N$
departure parities differs. With step $h$ departing at time
$h-1$, the last such step satisfies
$$
 \max\{1\le h\le N:T^{h-1}x\not\equiv T^{h-1}y\bmod 2\}
          =\min\{t\ge0:T^tx=T^ty\}.
$$

## What it says

The running minimum conceals some even departures. They appear
in $P$ as rises whenever $D$ reaches a strict new low. Given a
path attained by a start in the stated range, try each final
depth $0\le a\le P_N$. Undo the indicated rises and recover
the corresponding start modulo $2^N$. Take its representative
$x$ in $[1,2^N]$ and keep it if $3^N x^2\le4^N$ and it gives
the observed path. At least one candidate survives. All such
candidates give the same integer at $N$. The observation therefore
determines the entire subsequent orbit.

## What it does not give

The start can remain ambiguous even for an infinite observation.
For $N=32$ both $27$ and $82$ are below $(4/3)^{16}$. They
step to $41$ with opposite parities, both giving $P_1=1$.
Here are the next $31$ steps from $41$, with one for odd.
The last column gives the cumulative excess from $41$.

| Start | Departure bits | End | Excess |
| --- | --- | --- | --- |
| 41 | 1011111010 | 91 | 4 |
| 91 | 1101110111 | 593 | 10 |
| 593 | 10100111011 | 638 | 13 |

The excess stays nonnegative throughout, so neither walk
makes a new low after the first step through time $32$.
Their $P$ paths thus agree through $32$ and hence forever.

The size restriction matters. At $N=4$, the paths of sites
$4,2,1,2,1$ and $6,3,5,8,4$ both give $P=(0,1,2,3,2)$.
Their endpoints differ. No optimal size cutoff or convergence
of the recovered orbit is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_index|L13798]]
estimates how often the same excess $D$ stays above a barrier.
The [[theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_proof|inverse section estimate in L13913]]
bounds the reversed offset by less than $1/2$ when the $i$th
one from the right lies at position at least $2i+1$ for each
$i$. A strict new low gives that spacing here. The last exits
of the observed path then locate the last parity difference,
where the proof bounds both states to force their meeting.

[[theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_index|L14376]]
gives a threshold for recovery with probability tending to one
when one block loses its order and keeps its count. Here the
lost information consists of the locations of the strict new
minima among the rises of $P$. The recovery is pointwise for
all starts in the indicated interval.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research, library and paper were searched for Pitman paths and
transforms, running minima, strict new minima, last upward exits,
odd count walks, $2J_i-i$, $D_i-2\min D_j$, $D_i+2A_i$,
$P_i=A_i+B_i$ and $2/\sqrt3$. No outside literature search
was made. The comparison makes no claim of priority.

## Standing

Proved, tier 0. The statement and method come from section 1
of the working proof described in the
[[research/models_computation/tao_power_rate/pitman_endpoints|report on endpoint recovery]].
The GPT-6 card author read the definitions and that section in
full and derived the last exit rule, both state bounds, the
short suffix cases and the conclusions about later times.
The author also read the endpoint argument in a second working
text without deriving its product estimates here.

The working texts do not specify their writers' models. A
Fable 5.2 reader independent of the writers and the card author
checked the deterministic argument in section 1, including the
last change and the five short suffix cases. A separate GPT-6
reader checked the derivation on this card and the examples.
These readings carry no verification tier.

**Dependency roles.** The proof is elementary. The comparisons
above supply context. The second argument uses
[[theory/g0_cycles/L13889_distinct_odd_product/_index|the product bound of L13889]].
The proof here estimates the additive term of the parity word
directly and needs no other claim.

## How to verify

In the [proof](_proof.md), check that the last different step
takes the deeper walk to its minimum for the first time. Then
check the saving of $1/2$ at the last parity change and both
congruences for suffix lengths one through four. The example
table can be checked by applying $T$ along each row.

## Roadmap

The endpoint and minimum statements require no further input.
