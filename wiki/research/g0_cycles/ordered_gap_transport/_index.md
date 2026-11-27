---
name: research/g0_cycles/ordered_gap_transport
title: Ordered integer gaps, rounding cuts, and matching
desc: >-
  Compares consecutive-rank rounding with residue-filtered integer matching.
  Explicit cuts reject the prescribed close-gap rational fixtures; a large-gap
  fixture defeats all bounded-weight row cuts and admits locally exact integer
  matchings. Value coupling and uniform domain selection remain missing.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# Ordered integer gaps, rounding cuts, and matching

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/ordered_gap_transport/evidence/_index|evidence/]]: Exact arithmetic diagnostics for ordered transport, rounded gap cuts, the bounded-weight obstruction, locally lifted integer matchings, residue refinement, shared-value propagation, and the prescribed affine controls.

[[research/g0_cycles/ordered_gap_transport/matching|matching]]: Defines the rank-domain matching relaxation, its explicit rational-center lift, and two tested repairs. Fixed-width residue refinement finds a finite deficiency; shared-value propagation empties finite rational boxes, without a uniform cycle-exclusion argument.

[[research/g0_cycles/ordered_gap_transport/sources|sources]]: Identifies the exact inspected Gomory and Hall statements, limits the source claims to the read pages, and gives self-contained derivations of the rounding and finite matching facts consumed by the comparison.

***

Neither tested instrument supplies a uniform exclusion of nontrivial positive
integer cycles. The deciding examples distinguish two failures:
[[theory/g0_cycles/L2160_bounded_weight_gap_rounding/_index|bounded transport-row
multipliers can leave every rounding modulus ineffective]], while
[[theory/g0_cycles/L2161_residue_matching_lift/_index|locally exact integer
edges can satisfy every Hall inequality without agreeing at shared ranks]].
The claims are author-recorded, tier 0;
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the positive-integer
cycle target L526]] remains open.

## Ordered finite-set argument

Extract the distinct odd states of one positive integer cycle, sort them as
$y_0<\cdots<y_{K-1}$, and retain its successor permutation and exact rows

\[
 my_i+c=2^{e_i}y_{\pi(i)},\qquad e_i\ge1. \tag{1}
\]

For the target, $m=3$, $c=1$, and $\pi$ is one $K$-cycle. Positivity and
ordinary odd integrality give the nonnegative **integer** coordinates

\[
 x_0=(y_0-1)/2,\qquad x_j=(y_j-y_{j-1})/2-1\quad(1\le j<K). \tag{2}
\]

This is where the argument uses one ordinary integer orbit. An ordered
rational set may violate the gap bound; even when it satisfies that bound,
the coordinates in (2) need not be integers. A 2-adic orbit supplies no
such positive ordered set. Denominator clearing replaces $c=1$ by another
offset and is a separate control.

The proposed whole argument is:

1. Extract (1)–(2) with the same primitive rank $K$ throughout.
2. For every $K>1$, obtain either a rounded row inequality incompatible with
   (1)–(2), or rank domains whose residue-filtered graph has a Hall deficiency.
   **[GAP]** A uniform construction of either certificate is missing.
3. The case $K=1$ is elementary: $(2^e-3)y=1$ with $y$ a positive integer
   gives $e=2$, $y=1$. Reinserting the even steps gives the trivial cycle.

Step 2 is not a weaker proved intermediate target. If supplied for all
nontrivial positive integer configurations, it would exclude all of them.
The tools below test a construction for this step, rather than asserting
its availability from integer-hull existence.

## An explicit rounded interval cut

The exact rows in (2) form $Ax=b$ with integer coefficients. For an integer
combination $a\cdot x=\beta$ of these rows and an integer $d\ge2$, the
fractional-row cut is

\[
 \sum_j(a_j\bmod d)x_j\ \ge\ \beta\bmod d. \tag{3}
\]

For nonnegative integer $x$, its left side is nonnegative and is congruent
to $\beta$ modulo $d$, proving (3). Negative coefficients and negative
row multipliers cause no problem; residues are always in $[0,d-1]$.
The [[research/g0_cycles/ordered_gap_transport/sources|source note]] identifies
the selected Gomory argument and the independently rederived part.

For $m=3,c=1$, sum the rows of two adjacent source ranks $i,i+1$ and take
$d=2$. All coefficients vanish modulo 2 except that of $x_{i+1}$.
The right residue is

\[
 \epsilon_i=(1+\mathbf1_{e_i=1}+\mathbf1_{e_{i+1}=1})\bmod2.
\]

Thus the concrete cut is $x_{i+1}\ge\epsilon_i$: adjacent values with
the same indicator $e=1$ are at least four apart; otherwise they are at
least two apart. The coefficient 3, offset 1, and odd lattice are used in
this residue calculation. It is a real local integrality cut, not an
evaluation of the solved cycle's denominator.

A first repair uses the full adjacent valuations. For any odd $m,c$ in
(1), if $e_i=e_j=e$, then $y_j-y_i$ is divisible by $2^{e+1}$;
if the exponents differ, its 2-adic valuation is their minimum. This follows
by subtracting the two rows and using oddness of the targets and of $m$.
Consequently an adjacent positive gap is at least $2^{e+1}$ in the first
case and $2^{\min(e_i,e_j)}$ in the second. This refinement is still a
necessary condition for all the prescribed integer controls, including
the other multiplier and sign.

## First tests and the stronger obstruction

All counts below are recomputed exactly by the
[[research/g0_cycles/ordered_gap_transport/evidence/_index|finite evidence]].

| Fixture | $K$ | Gaps below 2 | Violated adjacent cuts (3) at $d=2$ | Violated full-valuation gap bounds |
| --- | --- | --- | --- | --- |
| $(217,355,281,451,353,559)/59$ | 6 | 5 | 5 | 5 |
| Its integer clearing, offset 59 | 6 | 0 | 0 | 0 |
| Critical literal-offset-one fixture | 918 | 42 | 60 | 77 |
| Mechanical literal-offset-one fixture | 306 | 0 | 0 | 0 |

The clearing's zero in the rounded-cut column refers to its actual offset-59
rows, not to substituting it into the offset-one parity formula. All its
tested interval cuts hold. The 918-state fixture is the `critical_word`
retained with the
[[research/g0_cycles/changing_mass_trace/_index|changing-mass argument]];
its minimum exceeds 8000, but large minimum does not imply large rank gaps.

The harder fixture uses
$e_t=\lfloor(t+1)485/306\rfloor-\lfloor t485/306\rfloor$.
Its rational cycle has 306 distinct states, minimum between 72058 and 72059,
and every adjacent gap greater than 163. It satisfies every basic and
valuation-refined gap bound above. In its coordinates (2),
$80<\min_jx_j<81$, and the common denominator is coprime to all integers
from 2 through 81.

A second repair allows all source subsets and signed row multipliers,
and lets the division modulus be arbitrarily large. L2160 proves that
every such cut with $|w_i|\le11$ still holds on the harder fixture.
The proof uses the bounded changes of cumulative coefficients in ordered
gap coordinates; it does not enumerate subsets or division moduli.
It includes equal-weight rank intervals and dyadically normalized rows.

Unbounded multipliers can isolate the unique rational solution of a fixed
word. The evidence constructs that cut as a boundary check: it eliminates
the fixture, but is exactly full-cycle nonintegrality in another form.
It is not the missing uniform supplier. Nor does L2160 rule out a new
inequality involving the gaps, successive cut rounds, or an effective
selection of larger multipliers. No such construction is supplied here.

## Matching and its repairs

The [[research/g0_cycles/ordered_gap_transport/matching|matching argument]]
uses actual odd integers in rank domains and exact affine edges, with the
offset retained. The harder fixture admits a perfect matching in disjoint
domains of width 96 even after reduction modulo 12. The matched edges
disagree at 202 shared ranks between their incoming and outgoing values.
Hence no Hall subset, consecutive or otherwise, is deficient in that graph.

Two repairs were tested. Raising the residue modulus to 48 while holding
width 96 fixed produces 127 source ranks with no neighbor. Enforcing the
same value at an incoming and outgoing rank eliminates the tested rational
domains even at modulus 12. Both are valid finite tests. Neither supplies
domains or a termination argument uniformly for every unknown positive
integer orbit; the first uses one specified residue pattern and the second
uses explicit bounded sets of integers.

## Controls and consequence

The evidence preserves the positive $3x-1$ cycles through 5 and 17, the
$5x+1$ cycles through 13 and 17, the trivial $3x+1$ cycle, and the
offset-59 clearing. Every literal row is checked with its actual $(m,c)$.
The generic cut and matching rules cannot reject genuine integer cycles.
An exclusion of a rational fixture uses its failure of an integer necessary
condition or of consistency inside specified integer domains; it is not an
exclusion of a genuine orbit.

The [[research/g0_cycles/outside_cycle_mechanisms/_index|earlier finite-set
tests]] lack support-preserving growth or an estimate on off-matching pairs.
The failures here are different: bounded row multipliers lose rounding
strictness, and edgewise integer existence loses shared-value consistency.
The [[research/frontiers#G0: no nontrivial cycles|recorded G0 failures]] are
not extended to methods outside their hypotheses.

The proposed uniform certificate step remains unsupported after these repairs.
There is no further concrete uniform repair established here. Reopening needs
a construction that leaves the bounded-multiplier class or supplies coupled
rank domains uniformly, with a reason it avoids fixed-word elimination and
unbounded finite search. This is a failure point for the tested instruments,
not a general impossibility theorem for integer programming or matching.
