---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs
desc: |
  Simultaneous inverse support, balanced-loop conductors and source-incidence mean constraints leave the ordinary positive-cycle supplier open.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:27Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs

***

The target is that every positive shortcut-Collatz periodic point is 1
or 2. All results here retain author standing. The actual source is one
positive ordinary integer cycle, with literal odd rows
$3n_i+1=2^{a_i}n_{i+1}$. Rational words, paths and nonunit clearings
test proposed mechanisms but do not provide that premise.

## Whole argument and exact gaps

Pass to distinct states at the least odd period, fix their prime support
$S$ together with $2,3$, and use
[[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857's literal signed-product acceptance]].
Three routes would complete the argument:

1. **Counting.** Conditional on L7856's label injection,
   [[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876 bounds eligible source products]]
   jointly for both signs by $C(r,b)$. The coprime cyclic refinement is
   [[theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget/_index|L7877]].
   **[GAP 1: unknown.]** Force excess distinct accepted rows from every
   nontrivial positive ordinary source, or prove enough growth in another
   precisely bounded supported family. Counting possible labels does not
   force them to be occupied.
2. **Integral descent.** **[GAP 2: unknown.]** Select a proper simple
   accepted raw loop on the source vertices, or with raw maximum at most
   the source maximum. **[GAP 3: unknown.]** Prove its compressed defects
   are even integers. Then
   [[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|L7867 supplies a nonconstant integral normalization of smaller maximum]],
   contradicting a least-maximum nontrivial source. Descendant support
   need not be retained for this argument.
3. **Backward generation.** **[GAP 4: unknown.]** Find a nonfixed accepted
   seed congruent to a source phase modulo $3^k$, with every intermediate
   inverse row supported, and force sufficiently many distinct supported
   predecessors to contradict a finite consumer. One successful lift is
   insufficient. Genuine inverse moves preserve eventual forward orbits,
   so they cannot create a second cycle from the source basin.

The whole counting supplier is equivalent to the target conditional on
its consumer; no strictly weaker keystone is asserted. The first route
does not fail merely because its current consumer is exponential. Its
source-forced supplier remains unproved. The other two routes also retain
their stated missing inputs.

Here $b$ counts proportional prime-signature classes, not odd primes.
One cannot infer $r\le b-2$: the negative cycle $(5,7)$ has $r=2,b=3$.
The safe $r\le b$ yields only $k\le C(r,b)\le2\cdot3^{b-2}$ under
the consumer's distinct forced-class hypothesis. Finite near-linear row
counts on particular supports imply no universal linear bound.

## Full support graphs and what they add

For fixed $S\ni2,m$, use positive odd $m$-free supported vertices and
actual rows $mu+c=2^a v$, $c=\pm1$, when the successor is supported.
Each sign gives a functional graph. If an allowed odd prime exists,
the vertex set is infinite. Only its eligible edge set is conditionally
finite under the retained neighbor theorem.

The control labels refer to literal sources: M5 and M17 are the negative
unit-3 cycles through 5 and 17; F13 and F17 are the positive unit-5 cycles
through 13 and 17. P7 is the path $7,11,17,13,5,1$ ending at 1 again.
R47 is the offset-47 cycle $(65,121,205,331)$ with word $(1,1,1,4)$;
the same word has unit rational states divided by 47.

The full support enumerator is conditional only on L7856's finite Pell
reduction, not its separate label injection. It reconstructs each
relevant square class, its fundamental unit, the supported local
valuation bounds and every permitted Pell index. Every resulting row is
checked as an exact ordinary unit equation. The resulting counts are:

| Source support | Additional odd primes besides $m$ | $+1$ rows | $-1$ rows |
| --- | --- | ---: | ---: |
| M5, $m=3$ | $5,7$ | 2 | 3 |
| M17, $m=3$ | $5,7,11,13,17,37,41,61$ | 27 | 25 |
| F13, $m=5$ | $3,11,13,83$ | 7 | 4 |
| F17, $m=5$ | $3,17,43$ | 6 | 1 |
| P7, $m=3$ | $5,7,11,13,17$ | 11 | 10 |
| R47, $m=3$ | $5,11,13,41,331$ | 4 | 4 |

The last row enumerates unit-offset equations on the R47 state support;
it is not an all-height classification of offset-47 equations.
No nonfixed eligible unit-row input in either sign is congruent to any
source phase modulo $m^k$ on the cyclic controls. This assertion is
conditional at all heights. It neither classifies the support of an
unknown positive cycle nor assumes the counting theorem independently
verified.

Full support is strictly larger than a source-product coset. M17 support
contains the negative cycle $5\to7\to5$, but each of its two ratios
lies outside the M17 source group: the source generators have equal
7- and 13-valuations and these ratios do not. In-edges such as
$427\to5$ and $875\to41$ enter identified cycles. They do not create
forward paths from one cycle to another, since a cycle vertex already
has its fixed successor.

The proposed statement that every nontrivial positive cycle has a
nontrivial smaller-maximum cycle on its support is globally equivalent
to the target by well-ordering. A strict-support descent statement is
also globally equivalent, but is a different per-source requirement.
Neither follows from graph finiteness or from the existence of an in-tree.

## Nonfixed seed selection and its repairs

[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_index|L7880 proves simultaneous intermediate integrality]]:
for $t=n_j+m^kz$ the $l$th backward state is

\[
 u_l=n_{j-l}+2^{B_l}m^{k-l}z,\qquad
 B_l=a_{j-1}+\cdots+a_{j-l},\quad 0\le l\le k.
\]

For positive odd seeds and unit offsets these are all positive odd
integers. The remaining requirement is simultaneous prime support.
An $m$-divisible final state is terminal for further integer predecessors.

The height-limited test enumerates every supported nonfixed seed
$t\le10^{12}$ in every phase congruence, whether or not the seed itself
already has a supported successor. All fail support at the first inverse
row: there are 44 trials on M5, 189 on M17, 45 on F13, 12 on F17 and
160 on the offset-47 source. The formula and each intermediate integer
state are checked before the support test.

A second selector takes
$t=n_jp^{h\operatorname{ord}_{m^k}(p)}$, for every allowed prime
$p$ and $h=1,2,3$. It enforces the residue and seed support without a
height cap. All 303 tested seeds fail first-row support; 293 exceed
$10^{12}$ and the largest has 23441 bits. This is a finite selector
family, not a proof excluding other source-dependent choices.

Allowing arbitrary true predecessor words also has a complete conditional
description on the control graphs. The only proper $m$-free ancestors
of the M17 cycle are $875\to41$ with exponent six; for F13 the only
one is $1331\to13$ with exponent nine. M5 and F17 have none. The full
$m$-free basin of 1 inside P7 support is
$\{1,5,7,11,13,17,85\}$. Vertices divisible by the multiplier are
outside this eligible graph and, when encountered backward, are terminal.

Support enlargement permits some full lifts without repeatability.
For the trivial unit-3 period with P7 support, seed 13 lifts to 17 and
then $67/3$, while 7 lifts to the terminal state 9. For the M5 word
using the larger M17 support, seed 41 at phase 5 lifts through 55 to
37; seed 61 at phase 7 lifts through 41 to 55. Neither endpoint admits
another phase residue. Both seeds were already on the M17 eventual
cycle. These are enlarged-support diagnostics, not generation inside
the smaller source's original support.

The positive supported sign-switching loop
$5\to7\to11\to17\to13\to5$ uses a negative first row and positive
remaining rows. It is not a cycle of either fixed-sign map.

## Narrow counting families

For a cyclic source, two-jump weight-one vectors have the form
$h=b\mathbf1+d\mathbf1_I$, with interval length $l$ and
$kb+ld=1$. Exhausting $-31\le d\le31$ gives:

| Source | Vectors | Distinct eligible outputs |
| --- | ---: | ---: |
| M5 | 32 | 2 |
| M17 | 189 | 7 |
| F13 | 63 | 3 |
| F17 | 63 | 3 |
| R47 | 64 | 0 |

Every eligible output is an original source row. For a path, pad the
coefficient vector by zero. At most two jumps then means one constant
nonzero interval, whose integer weight one forces a single coordinate.
This path statement holds at every coefficient size.

Equal-length arc quotients have weight zero and are not directly eligible.
Multiplying either orientation by each source ratio repairs the weight.
The exact test gives 13 eligible outputs from 336 distinct vectors on M17,
9 from 146 on the full P7 path, and 6 from 71 on the five-row P143 path.
These recover known coset outputs, without a new lower bound. Shared-prime
controls are checked by literal ratios, without applying a coprime-only
arc formula outside its hypotheses.

## Balanced-loop conductor repair

[[theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_index|L7881 gives a primitive simple loop with every edge proper]]
which passes every run-height condition and normalizes to denominator 13.
Thus shortening unchanged runs cannot replace conductor divisibility.
Changing only its five row identities' cyclic order leaves the same
exponent word. A ten-row changed-family witness cancels 13 but introduces
denominator 499, while remaining simple, primitive, proper and supported.

A finite prime-balance census, excluding trivial self-rows, gives:

| Row family | Nonself rows | Indecomposable balances of length at most 9 | Cyclic exponent orders |
| --- | ---: | ---: | ---: |
| P7 positive unit 3 | 10 | 3 | 35 |
| M17 negative unit 3 | 24 | 36 | 125 |
| F13 positive unit 5 | 7 | 2 | 2 |
| F17 positive unit 5 | 6 | 3 | 7 |
| M17 support, positive unit 3 | 26 | 3 | 35 |
| R47 support, positive unit 3 | 3 | 0 | 0 |
| P143 bounded positive unit-3 list | 29 | 14 | 63 |

P143 here is the height-$10^{12}$ graph on the prime support of
$143\to215\to323\to485\to91\to137$, not an all-height graph.
Every integral normalization in the negative-unit and multiplier-five
tests is a retained ordinary control cycle. The positive unit-3 cases
have none. Merging two five-row P143 balances tests all 437 cyclic
exponent words in six histograms, with denominators 13,499,6487 and no
integral normalization. Merging two eight-row balances tests all 22540
cyclic words, again without an integral normalization.

Those finite results have an exact all-length replacement. The
[[theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/prime_balance_example|five-prime balance certificate]]
gives the sharp bound $A/k\ge21/13$ on the ten nontrivial P7 rows.
It displays an indecomposable thirteen-row balance missed by the short
census, whose mean is smaller than $13/8$. The exact dual and convergence
through 15 nevertheless exclude every nontrivial balanced normalization
on that fixed row list, at every length.

More generally,
[[theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/_index|L7882 proves that normalization has minimum at most the largest original row input]].
The four positive unit-3 row lists above have largest inputs
833,2083333,533,104533. Exact first descent for every odd start through
2083333 therefore excludes integral normalization of every nontrivial
balanced multiset from those lists, without any length restriction and
even if normalized numerator support grows. The conclusion is unconditional
for the finite literal lists; their full-graph coverage remains conditional
where stated.

## Source incidence and the remaining selection problem

Let $B$ have prime-valuation columns $v(n_{i+1})-v(n_i)$ away from
$2,m$. If its rational rank is $k-1$,
[[theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_index|L7883 proves a source-specific mean law]]:
every balanced multiset of accepted weight-one source products has length
$kt$ and total exponent $At$ for a positive integer $t$. Pairwise-coprime
source states satisfy this hypothesis. All retained cycle controls also
have rank $k-1$. Unlimited accepted products do not change the mean in
this case, although different orders and same-mean cycles remain possible.

In particular, positive products generated from a negative-unit source
cannot close an all-positive balanced family under this rank condition;
their individual acceptance does not evade the source mean. The full-support
M17-to-M5 comparison escapes the source-group hypothesis and changes the
mean from $11/7$ to $3/2$. It demonstrates a genuine structural opening,
without supplying it for unknown positive sources.

The next mathematical obligation is to exploit ordinary periodic-source
arithmetic in selection. A successful argument must force either enough
distinct supported pairs for its quantitative consumer, or a balanced
accepted loop with exact integral normalization and strict descent. The
source-coset mean law permits same-mean word changes; full-support selection
permits mean changes outside that group. Both remain possible scopes, and
the control tests distinguish them. Neither has a universal positive-source
supplier. Repeating conductor searches on the known convergent finite row
families cannot supply one, by the all-length minimum-anchor argument.

## Evidence and standing

The [shared evidence](../../../../theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence/_index.md)
rebuilds every table, declared finite domain and literal witness in this
analysis. Exact inputs and implementation are retained with the claims;
cached success output is not an input. All-height graph coverage is
conditional on L7856's finite Pell reduction. The new elementary arguments
and finite witnesses do not use its label injection or an external S-unit
theorem. No new independent tier, target refutation or whole-pillar proof
is asserted.

The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|product and deflation analysis]]
gives support-preserving square and odd-index reductions, exact alternating
closures on the controls, and the augmented incidence law. Independent first
reductions retain the source mean; dependent added directions and ordinary
positive-source acceptance remain distinct open requirements.
