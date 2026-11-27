---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/limits
title: "Exact scope of contour and counter suppliers"
desc: "Retained failures distinguish original-clock optima, local price cuts, formal tapes and bounded residuals from the whole H2 supplier."
tags: []
sources: []
created: 2026-10-28T01:25:09Z
updated: 2026-10-28T01:25:09Z
---

# Exact scope of contour and counter suppliers

***

The lossless graph and contour proofs are
[[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774]] and
[[theory/g2_divergence/L8775_h2_bounded_core_contours/_index|L8775]].
All examples in the tables below are fixed positive convergent sources;
their complete initial envelope is six, using a checked eventual $1,2$ tail.
They are not divergent H2 realizers or globally minimal counterexamples.

## Exact finite excursion certificates

An inverse-only path starts at the initial odd spine and follows incoming
ports. Its original attachment is one of that spine's positions. Its cost
is the largest smooth core of any visited spine. For each successful row,
an explicit path supplies the upper bound. A separate ordinary-point
traversal closes the entire strict sublevel: double every actual point of
each reached spine and normalize it. It finds no paid vertex. The inverse
depth bound justifies termination without any word-length cutoff. Thus the
following minima are exact at this attachment scope.

| Original $n$ | Original $(u,d)$ | Minimum peak core | Paid source $m$ | Order of $m$ | Join $(A,B)$ with $T^Am=T^Bn$ | Strict cut vertices |
| --- | --- | --- | --- | --- | --- | --- |
| 723 | $(181,2)$ | 8681 | 2031 | $(127,4)$ | $(12,1)$ | 13 |
| 32763 | $(8191,2)$ | 33097775 | 604671 | $(1181,9)$ | $(48,1)$ | 2343 |
| 2097147 | $(524287,2)$ | 2510902841 | 27183615 | $(53093,9)$ | $(57,1)$ | 2351 |

For $n=507$, a bounded inverse-only search stopped after 30000 expansions,
with 22259 queued states and last peak 19430281. This is not an all-length
exclusion. The known source 15231 joins at attachment seven, outside the
initial depth-two spine.

Allowing the unique forward edge as well gives a different optimization
problem: original attachment clocks can now move arbitrarily far into the
future. The full-graph strict sublevel is checked by the same ordinary-point
method, also including the actual forward even edge.

| Original $n$ | Minimum full-graph peak core | Paid source $m$ | Order of $m$ | Join $(A,B)$ | Strict cut vertices |
| --- | --- | --- | --- | --- | --- |
| 723 | 815 | 271 | $(17,4)$ | $(1,4)$ | 1 |
| 507 | 725 | 241 | $(121,1)$ | $(1,10)$ | 3 |
| 32763 | 59045 | 14761 | $(7381,1)$ | $(0,17)$ | 5 |
| 2097147 | 4782965 | 298935 | $(37367,3)$ | $(1,26)$ | 8 |

The retained path and whole lower cut together certify each value. No
priority-search success flag is accepted as a lower bound. These two
implementations are author checks, not independent mathematical review.
The much smaller second table refutes extending the initial-spine optimum
to arbitrary future attachments.

Additional partial inverse words are retained for $N=3,5,7,11$ in
$n=8^N-5$. They give sources $15231,919423,54367231,76268855103$ at
attachments $7,10,1,4$, with respective word lengths $23,37,58,23$.
Their exact ordinary coordinates and full words are in the evidence assets.
The $N=5$ witness also joins in the signed control at the tested clocks
(both endpoints are 2591), so no blanket signed failure is claimed.

## Failed links and what would repair them

| Proposed step | Standing and exact failure | Remaining repair |
| --- | --- | --- |
| Normalize an endpoint maximally before retaining its inverse branches | False: $T(723)=1085$ normalizes to the 3-divisible representative 723, while the paid source 2031 joins 1085 | Retain every port as in L8774 |
| Prune states whose core exceeds the original core | False: the exact first table requires expensive intermediate cores | A proved source-dependent excursion bound or a globally terminating selector |
| Finite contours and their boundary counts force local payment | False at this local scope: L8777 gives a complete 23-vertex contour at every odd $N\geq23$, with no paid vertex and 46 boundary edges | An inequality using the full divergent minimum and cofinal complete H2 returns |
| A finite residual with arbitrarily negative counter evades word-complete merger | False in L8773's actual-integer class: the reset and finite eliminating word force identity | Residuals unbounded in absolute value and word-avoiding tapes remain outside the theorem |
| H2 alone replaces word completeness in that merger argument | Not supplied; the signed positive cycles $5,7,10$ and $1$ give a bounded residual with counter tending to minus infinity and no join | A specifically positive divergent $3x+1$ argument, plus actual residual control |
| A fixed-three-unit irrationality estimate follows from H2 geometry | False at formal-tape scope: on $(110)^\infty$, $R_i=4(8/9)^i$, and after three retained terms the omitted valuation is $3i+11$ while height is $9^i$; $9^{100}>2^{311}$ | Additional ordinary-source arithmetic or a different growing-block estimate |
| Shallow complete-depth geometry forces the paired $32/23$ macro dictionary | False at formal-tape scope: $(110)^\infty$ and $(1110)^\infty$ have bounded depths and expanding multipliers but no such pair | A theorem for the one positive divergent minimum, not for arbitrary formal H2 tapes |

The formal tests in the last two rows have negative or nonintegral realizers:
$-5$ for $(110)^\infty$ and $-19/11$ for $(1110)^\infty$. Positive inputs
$8^N-5$ supply arbitrarily long finite prefixes of the first tape, with the
source changing with $N$. None refutes the stronger ordinary divergent-H2
forcing statement. The fixed-unit comparison concerns the proposed use of
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822's tower estimate]]: its tower hypotheses are not supplied by bounded-depth geometry alone.

## Live interpretation

An output either joins the original orbit or lies in another grand orbit.
This partitions outputs, not the information a proof may use. A joined-source
construction may use global facts about the already-paid half-source. An
identity expressing a transport by two height series does not prove that all
arithmetic constructions have been exhausted.

The best tested selector interface retains all ports and exact original
clocks. Its open link is still the existence of a paid vertex in some
finite contour at an arbitrary full H2 minimum. The explicit local failure
does not exclude a larger source-dependent bound. The bounded-counter
consumer and the restricted nonmerging filter also retain their precise
hypotheses; neither is an unconditional source supplier.
