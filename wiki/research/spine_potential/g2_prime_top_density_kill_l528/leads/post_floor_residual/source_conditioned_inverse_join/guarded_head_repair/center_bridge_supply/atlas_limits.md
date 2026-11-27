---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/atlas_limits
desc: "Complete source and cycle-clock tests locate the precise limits of fixed integer-center atlases without a tail-length cutoff."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/atlas_limits

***

Use the five centers $\{-1,-5,-7,-10,-17\}$ with period words
$1,110,101,011,11110111000$. The bridge formula and source-height
bound are proved in L6031. They require the full integral source test
and a separate unit test. The maximal unrestricted donor run need
not be the maximal unit run: endpoint 35 receives nonunit 15 by $11$
with clock $9/4$, and unit 23 by $1$ with clock $3/2$.
All compatible original run lengths, including zero, and identical
tails with different runs must be admitted. The pure donor
$1819\xrightarrow{110}2047$ already gains $9/8$ at original time zero.
These cases prevent omissions from masquerading as new cascade gains.

Let $h_6(z)$ denote the positive factor left after removing powers of
2 and 3. Every center bridge satisfies

\[
 h_6(x_s-c_1)=h_6(m-c_2).
\]

At splice zero write $n-c_1=2^{a_1}3^{b_1}h$. Every possible strict
gain in this fixed atlas must lie in the finite list

\[
 m=c_2+2^a3^b h>0,\qquad 2^a3^b h<n-c_1.
\]

Clock-one ties use equality and $m<n$. Filter units explicitly. With
these centers all candidates are at most $n+16$. This is a finite
source reduction, not a limit on word length or tail depth.

For finite test sources that all reach 1, let $\sigma(z)$ be their
first time to 1, $O(z)$ its odd count and $J(z)=2O(z)-\sigma(z)$.
A listed candidate is a bridge at some common endpoint if and only if

\[
 J(m)+a+2b=J(n)+a_1+2b_1.
\]

To prove necessity, extend a meeting to 1. Adding a $1,2$ cycle
multiplies a clock by $3/4$, which preserves twice its ternary exponent
plus its binary exponent. Conversely the equality makes the required
clock ratio differ from the two first-hit clocks by an integer power
of $3/4$. Adding enough cycles to either side realizes it. Common
endpoints and that ratio imply the center collision. This includes
all future cycle traversals and arbitrarily long tails.

Closing every candidate trajectory proves that 27 and the unit 127
have no accepted gain or smaller tied source at splice zero in this
atlas. These are convergent examples, not counterexamples on the
finite-completion domain. Moving the splice matters: for 127 at
$s=14$, $x_s=154$, the collision $F_0(-10)=-5$ supplies donor 77
at time 15, with global gain $32768/19683$.

At a specified endpoint $x_t$, positive carry bounds every improving
source by $\lfloor x_t/A_t\rfloor$. For $n=1567,t=7$ this cap is 1567,
$x_t=8930$, and closing every unit source in the pool gives exactly:

| Source | Incoming length | Odd count |
| ---: | ---: | ---: |
| 703 | 74 | 49 |
| 937 | 76 | 50 |
| 1055 | 73 | 48 |
| 1249 | 78 | 51 |
| 1406 | 75 | 49 |

For each source, every $s\leq7$ and every pair of atlas centers, the
necessary relation

\[
 x_s-c_1=\gamma A_s(m-c_2)
\]

fails. Because arbitrary tails allow the whole actual original suffix
and donor word, that relation is also sufficient for such an unbounded-tail
center collision. Thus a larger tail table cannot recover any gain at
this endpoint while retaining these anchors. At $8191,t=0$ the two
improving sources 4255 and 6383 fail the same atlas test. Later
endpoints remain available: $8191$ has a valid donor 7475 by
$1100100101111101$ into $x_{51}=6743$, with gain $2^{35}/3^{22}$.

The complete source checks also certify unit 31's absence of gains
at time 55 and its empty donor 23 at time 56. All potential sources
are closed; an unfinished trajectory fails the check. These conclusions
are not inferred from an arbitrary exploration cutoff.

An unrestricted cascade represents every legal head already. The
inverse even edge is the bridge $c_1=-5,c_2=-10,X$ empty,$Y=0$,
with source $2x$ and clock $1/2$. The eligible inverse odd edge is the
same-center $-1$ bridge with one extra donor period, source $(2x-1)/3$
and clock $3/2$. Concatenating these edges represents every actual
incoming word. Full guards at every edge are essential.

A finite cascade test can still be informative, but its source cap and
tail depth remain explicit restrictions. In particular a positive
five-map center may have a contracting period, so a maximal donor run
is not automatically optimal. Checking only a tail can also miss
contraction inside the run: $11000$ has five-map clock $25/32<1$,
although its continuation by six ones has all tested later clocks
above one. No payment percentage from that predicate is a control-map
noncontraction theorem.

The atlas obstruction is a local representation failure, repaired by
rational effective centers in the companion pages. No source-conditioned
coverage theorem, nor a prohibition on one, follows from it.
