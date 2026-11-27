---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget
desc: |
  A uniform pair-rank budget, cyclic power selectors and exact accepted-loop integrality tests narrow the remaining source-forced generation gap.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget

***

The target remains exclusion of nontrivial positive ordinary cycles.
The whole argument has two closing possibilities: an impossible excess
of accepted rows in a fixed support, or a smaller nontrivial integral
cycle. Neither supplier is proved. The results below are author-recorded,
tier 0, and do not consume the integer counting or fixed-template
premises under examination. Uses of those premises elsewhere in the
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|support-generation sketch]]
remain conditional.

The [shared executable evidence](../../../../theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/_index.md)
recomputes all finite domains here. The literal sign and multiplier
controls T1, M5, M17, F13, F17 and F1, and the separate rational/offset
control R47, are defined in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation analysis]].
No rational or offset-cleared row is counted as an integer unit row.

## A cost bound that allows numerator and denominator splitting

The scalar rank of the source group cannot simply be assigned to its
accepted coordinates. On the ordinary five-row path from $143$,

\[
 \frac{430}{429}\frac{646}{645}\left(\frac{274}{273}\right)^{-1}
 =\frac{4522}{4521}
\]

gives $1507\to2261$. The character $v_{13}-v_{11}-v_7$ vanishes
on $2,3$ and all six source states, but is $-1$ on both new states.
The scalar coordinate rank increases from $8$ to $9$. Ratio membership
does not imply coordinate membership, even in rational division saturation.

[[theory/g0_cycles/unit_support/L7870_signature_pair_rank/_index|L7870]]
supplies a uniform replacement. Let $r$ be source ratio rank, $b$ the
number of rational proportionality classes of the nonzero prime-signature
rows, and $f$ the number of classes with fixed nonzero orientation on
the eligible family. Then every accepted product, at arbitrary integer
coefficient size, belongs to a pair group of rank at most

\[
 R_{\rm pair}\le r+b-f.
\]

For a nontrivial positive unit-$3$ cycle of length $k$, the $2$ and $3$
classes have fixed distinct orientations. If $q$ primes divide two or
more distinct source states, then

\[
 R_{\rm pair}\le r+k+q\le2k+q,
 \qquad q<\frac{k^2}{2}\log_5(24/5).
\]

The second inequality uses the ordinary unit equation and integer
cycle numerator, not just scale-invariant ratios. These are cost bounds
fixed before generation; they do not supply accepted pairs. No general rank-based S-unit counting theorem is consumed here.
[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]]
instead proves a conditional integer-neighbor consumer directly from
scalar-rank parity fibers and prime-signature zero sets. It does not
identify scalar rank with the pair rank just bounded.

For source pairs together with all accepted outputs in the box below,
the exact observed ranks are:

| Source | Ratio rank $r$ | Signature classes $b$ | Fixed classes $f$ | Pair rank | Bound $r+b-f$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| T1 | 1 | 1 | 1 | 1 | 1 |
| M5 | 2 | 3 | 2 | 2 | 3 |
| M17 | 7 | 9 | 2 | 11 | 14 |
| F13, F17 | 3 | 5 | 2 | 3 | 6 |
| Five-row path from 143 | 5 | 10 | 2 | 6 | 13 |
| Seven-row path from 2375 | 7 | 11 | 2 | 8 | 16 |

R47 has reduced-fraction pair rank $4$ and bound $9$, but these source
fraction pairs have gap $47$, not $1$. Its tested accepted unit set is
empty. A small budget alone has not restored unit integrality.

## Exact signed-product and coefficient-line tests

The box test uses every $h_i\in[-2,2]$ with $\sum h_i=1$. It tests
the oriented ratios $(mn_i+c)/(mn_i)$ and verifies the exact positive
integer unit row, including its dyadic exponent and prime support.
The paths from $31,55,95$ use their first eight rows, the path from
$143$ its first five, and the path from $2375$ its first seven.
The path from $7$ includes the row at $1$ and stops at repetition.

| Source | Weight-one vectors | Distinct eligible outputs | Outputs outside the source |
| --- | ---: | ---: | ---: |
| T1 | 1 | 1 | 0 |
| M5 | 4 | 2 | 0 |
| M17 | 7875 | 11 | 4 |
| F13, F17 | 18 each | 3 each | 0 |
| F1 | 4 | 2 | 0 |
| Path 7 | 1686 | 7 | 1 |
| Path 31 | 37080 | 9 | 1 |
| Path 55 | 37080 | 10 | 2 |
| Path 95 | 37080 | 9 | 1 |
| Path 143 | 365 | 6 | 1 |
| Path 2375 | 7875 | 8 | 1 |
| R47 | 80 | 0 | 0 |

These are complete boxes, not classifications of arbitrary signed
products. M17's new inputs are $125,1517,407,3355$; for example
$3\cdot125-1=2\cdot187$. The path from $55$ gives
$3\cdot40733+1=8\cdot15275$ with vector
$(1,1,0,-1,-1,-1,1,1)$. Thus ordinary adjacency, or either sign of
cyclic incidence, does not itself imply absence of new products.

[[theory/g0_cycles/unit_support/L7872_coefficient_line_bound/_index|L7872]]
bounds a nonconstant full coefficient line by $2(b+1)$ accepted pairs,
or $2(b-f+1)$ on a fixed-orientation eligible domain. It uses strict
convexity on each signature interval and covers all coefficient sizes.
The first test takes all $h=e_i+t(e_j-e_\ell)$, $j<\ell$,
$-40\le t\le40$: $1152$ nonconstant lines and $93312$ parameter
positions. The maximum observed count on one line is two. This line
catalogue misses the separately accepted higher-arity rows $40733$
and $3214483$ on the paths from $55$ and $2375$.

The exact failed extension is from a bound on one line to a bound on
all coefficient vectors. A signature chamber in dimension at least
two contains infinitely many such lines. No global count or lower
bound follows. Higher-dimensional accepted products remain a live
supplier candidate, with a proved pair-rank budget and no forcing law.

## A cyclic identity with an exact power-acceptance test

For a source period of length $k$ and exponent total $A$, take an arc
of coprime length $\ell$ and exponent sum $B$. Choose $bk+d\ell=1$.
The coefficients $b+d$ on the arc and $b$ elsewhere have weight one.
[[theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance/_index|L7869]]
proves that for $E=bA+dB>0$ their acceptance is exactly

\[
 mU^{|d|}+c=2^E V^{|d|},
\]

where $U,V$ are the coprime endpoint quotients in the appropriate
orientation. Even powers force $E=2$ for $3x+1$, $E=1$ for $3x-1$,
and are impossible for $5x+1$. For odd $k$, the half-period choice
$\ell=(k+1)/2,d=2,b=-1$ requires $2B-A=2$.

The test takes every start and coprime arc length, then
$d=d_0+qk$ for $-2\le q\le2$, omitting $d=0,1,-1$.
The numbers of selectors for M5, M17, F13, F17, F1 and R47 are
$6,196,24,24,6,32$ respectively; none is accepted. T1 has no proper
arc. On a nonclosed path the identity has a nontrivial boundary
factor, explicitly $143/137$ in the five-row test. Thus the formula
uses closure, but closure has not been shown to force the power
equation, enough distinct outputs, or a usable descendant.

## Accepted-loop descent needs selection and integrality

An accepted raw edge has

\[
 3N_i+g_i=2^{e_i}N_{i+1},\qquad
 g_i=\gcd(N_i,N_{i+1}).
\]

A proper edge has $g_i>1$. A simple loop of such edges on the actual
source vertices normalizes to a strictly smaller positive rational
cycle. [[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|L7867]]
shows that it is automatically nonconstant. If integral, it contradicts
a source chosen with least maximum, regardless of the descendant's
prime support. A single proper chord closes with the original return
arc automatically; its exact integrality condition is
$2^{e+B}-3^{\ell+1}\mid g-1$.

For several proper edges, let $r_s,B_s$ describe the unchanged run
following proper edge $s$. Normalization is integral exactly when the
unique positive rational solution of

\[
 2^{e_s+B_s}t_s-3^{r_{s-1}+1}t_{s-1}=g_s-1
\]

is even integral. A necessary condition is $Y_s>2^{B_s+1}$ at each
proper-edge target $Y_s$. This makes the missing input precise:
select an accepted loop with short enough unchanged runs and the
required even-integral solution.

The graph test uses each whole path from $7,31,55,95,143,2375$ up
to $80$ rows or the first repeat, including its final successor.
All these paths reach $1$. It tests every ordered pair of distinct
vertices and every simple directed loop, without a length cutoff.

| Path start | Vertices | Accepted edges | Proper simple-loop records | Integral proper loops |
| --- | ---: | ---: | ---: | ---: |
| 7 | 6 | 5 | 0 | 0 |
| 31 | 40 | 45 | 2 | 0 |
| 55 | 42 | 48 | 7 | 0 |
| 95 | 39 | 46 | 3 | 0 |
| 143 | 38 | 45 | 3 | 0 |
| 2375 | 60 | 59 | 0 | 0 |

All fifteen records fail the height condition on some unchanged run;
overlapping paths mean they need not be distinct globally. The
nontrivial control graphs have only their original cycle and no proper
edge. Self-edges, which can merely yield the trivial quotient row,
are excluded. No result here says that an unknown nontrivial positive
cycle has no proper edge.

[[theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction/_index|L7868]]
does exclude a proper chord across two positive unit steps for every
odd multiplier. The separate finite search on odd $N\le100000$
prime to $3$ and lengths through $12$ finds two length-six chords
and one length-eleven chord. The absence through length five in that
test does not extend the proved two-step restriction.

## Repairs tested at the selection gap

Permuting the quotient rows of an ordinary cycle and clearing the
cumulative products of their successor/input ratios by the least
common denominator gives a primitive supported raw loop. For a row
$u\to v$, coprimality and $N_{i+1}/N_i=v/u$ imply
$(N_i,N_{i+1})=g(u,v)$, with $g$ exactly their gcd. Minimal clearing
makes the gcd of all raw states one, since any common factor could
be removed to give a smaller clearing denominator. Thus the loop is
accepted, with precisely its assigned original quotient rows.
It can have integral normalization and every edge
proper. But it supplies no new literal row. If its exponent word is
unchanged, its normalization is the original cycle and properness
makes every raw state larger than the corresponding normalized one.

Every row permutation was tested on the controls:

| Source | Permutations | Integral normalizations | Proper integral loops | Distinct normalized state sets |
| --- | ---: | ---: | ---: | ---: |
| M5 | 2 | 2 | 0 | 1 |
| M17 | 5040 | 840 | 833 | 1 |
| F13 | 6 | 6 | 3 | 1 |
| F17 | 6 | 6 | 3 | 1 |

For example F13 gives raw states $(429,1079,2739)$, gcds
$(13,83,33)$ and its original normalization $(13,33,83)$.
This refutes a universal ban on integral proper accepted loops while
failing the source-height condition required for descent. Arbitrary
offset clearing is a different operation: R47's clearing has offset
$47$ but endpoint gcds $1$, so is not accepted at all.

The affine block substitution with boundary map $H(x)=(7x+2)/9$
was also tested. For a block parameter $r$, its source block is
$(1,2)^r(2)$; its target is $(2)$ for $r=0$ and
$(1,1)(2,1)^{r-1}(3)$ otherwise. Enumerate cyclic block lists of
length one through four, entries $0$ through $3$, with some positive
entry, modulo rotation, retaining positive conductor. There are $94$
such lists; they are not all primitive. Every exact substituted word
introduces at least three numerator primes outside the source support
and the already allowed primes of $2,3,D$.
For instance $(1,2,2)$ has numerator primes $23,29,37$, whereas
$(1,1,3)$ has $7,19,31$, over denominator $5$ in both cases.
This finite support failure does not establish a universal failure on
the unknown integer-cycle domain.

## Remaining link

[[theory/g0_cycles/unit_support/L7871_ratio_rank_two_cycle_exclusion/_index|L7871]]
excludes positive ordinary cycles of source ratio rank at most two.
It uses nonnegative integer state valuations to force at most two
states, then checks the unit-$3$ words. The negative-offset two-cycle
and the multiplier-$5$ two-cycle survive; the offset-$7$ clearing of
$(5/7,11/7)$ explicitly fails the integer-unit premise.

The counting branch remains open at rank three and above. The full-support
consumer remains available, while
[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]]
supplies a direct conditional bound in scalar rank and signature classes,
valid for both signs jointly. Its opposing cycle-specific supplier is
unproved. The accepted-loop branch instead needs source-forced selection
and exact integrality. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget|joint-neighbor analysis]]
states both revised quantitative gaps and tests the orientation, height
and inverse-period repairs. A larger coefficient box, further row
permutations, or offset rescaling alone resolves neither gap.

The tested higher-arity outputs and cyclic arc-power equations remain
outside the coefficient-line obstruction. The short-run even-defect
system is a precise target for joint chord selection. These mechanisms
have undergone first tests and remain unrefuted on the target domain;
none is asserted to be a strictly weaker independently examined
keystone or a completed whole-target proof.
