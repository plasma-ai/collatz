---
name: research/models_computation/finite_binary_carry_surgery/integer_seams
title: "Integer seams and long balanced replacements"
desc: "An exact bounded-integer constructor repairs a complete pair failure; its conditional rank exposes the still-open unit forcing step."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T13:43:36Z
---

# Integer seams and long balanced replacements

***

The shortcut map is T_s(n)=n/2 for even n and (3n+s)/2 for odd n.
The unit cycle-exclusion target remains open. All results on this page
are author-recorded. Offset successes demonstrate literal integer
surgery for the same map on both sides; they are not unit transfers.

## A complete integer constructor

For one source cycle (n_i) of period p and maximum M, the graph has
states (i,x) with 1<=x<n_i. A match M advances both source and output
one step with equal parities. An insertion I(L) advances only the actual
integer output along L steps, and a deletion D(L) advances only the
source. Inserted and deleted words have equal numbers of zeros and ones.
Every seam endpoint must remain a state; every internal output label
must remain below M. Source and output may wind different numbers of times.

[[theory/models_computation/L5208_balanced_integer_seam_graph/_index|L5208 proves the complete finite endpoint construction and consumer]].
The periodic source supplies its balanced endpoints by solving a linear
integer equation in the repetition count. The bounded output functional
graph supplies all balanced endpoints from each integer below M by
solving the analogous equation on its eventual cycle. A target cycle is
not supplied. An SCC containing an M or D edge yields a closed walk
with positive source winding q and a literal output of weight
E_out=qE_source, where E=2k-p. Nonzero E excludes the unit terminal
cycle. This closes integer realization and complete height conditionally
on finding the component; its existence is the exact open step.

## Complete pair failure, repaired at the same offset

At s=13 take the literal source

    131,203,311,473,716,358,179,275,419,635,959,1445,
    2174,1087,1637,2462,1231,1853,2786,1393,2096,1048,524,262.

Its type is (p,k)=(24,15), E=6, and maximum 2786. Restrict insertions
and deletions to the two balanced pairs 01 and 10. The entire integer
graph has 24633 vertices and 35285 edges, with no source-advancing
edge internal to an SCC. This excludes the pair class over all source
windings and every smaller output, not just one proposed target.

The all-balanced graph has the same vertices and 97406 edges. Without
a target input it constructs three copies of

    211,323,491,743,1121,1688,844,422.

This target has type (8,5), E=2, and maximum 1688. Its primitive unit
denominator is 13, as is the source's; both are integers at the unchanged
offset 13. Start at source phase 2, with seam labels (311,211):

| Operation | New source label | New output label |
| --- | --- | --- |
| M, M | 716 | 491 |
| I(6) | 716 | 211 |
| D(4) | 419 | 211 |
| M, M, M, M | 2174 | 1121 |
| I(12) | 2174 | 211 |
| D(14) | 311 | 211 |

Every seam has output below source; all emitted internal labels are at
most 1688. There are 24 consumed and 24 emitted steps, each containing
15 odd inputs. The insertion may rise above the source label held at
that seam, so requiring every internal label below that particular
source label would discard this valid move. The global cap is retained.

The joint arithmetic and height regions for these insertions are in
[[research/models_computation/finite_binary_carry_surgery/lattice_height_regions|the exact lattice calibration]].
The twelve-step insertion has a unique admissible input at the used
seam and none at another seam of the same integer source.

A short second witness uses s=59. Its source and target are respectively

    133,229,373,589,913,1399,2128,1064,532,266
    221,361,571,886,443,694,347,550,275,442.

No pair seam walk connects this pair over any repetitions. The long
schedule from (229,221) is M,M,I(8),D(8): two matches give (589,571),
the insertion returns to output 221, and deletion returns to source 229.
Both windings are one and the maximum falls from 2128 to 886.
This is a simultaneous long replacement, not a legal sequence of pair
replacements hidden in a longer notation.

## What the move class still excludes

At offset 5 the source (23,37,58,29,46) has E=1. Its pair graph has
188 vertices, 311 edges and 20 dead states. It has no positive-winding
component despite having more edges than vertices. The all-balanced
graph has 565 edges and still has no positive winding. Thus simply
adding every length is not a universal offset descent theorem.

Deletions do repair other pure-insertion failures at offset 5. Sources
through 187 and 347, each of type (27,17), have maxima 4162 and 5098.
Their integer pair graphs have no insertion-only descent, but admit
match/insert/delete loops with maximum 76 and 58 respectively. The
source through 19 also reaches the cycle through 23 with deletions.
These exact witnesses are reconstructed by the common evidence entry.

A strict seam comparison can obstruct a particular lower integer cycle.
At s=283 the source through 821 has period 73 and maximum 35078;
the target through 53 has period 89 and maximum 18590. Both have
positive excess, and the source minimum exceeds 2s. The complete
phase-pair graph has no balanced connection over any windings.
This does not exclude every possible output for that source. The target
minimum is below s; no claim requiring all target labels above s is
refuted by this pair.

Ignoring seam order removes the word obstruction: the last-visit
normalization in L5208's proof matches positive-excess words after
suitable repetitions and inserts/deletes their balanced gaps. If target
maximum is below source minimum, order follows automatically. The
normalization assumes an actual target and cannot manufacture an
integer cycle. Under only a global cap it is a complete encoding of
smaller positive-excess cycles, rather than an existence proof.

## The explicit rank and exact failed local repairs

Assume a least-maximum nonterminal unit cycle exists. Below its maximum,
the bounded integer functional graph has only the terminal cycle.
[[theory/models_computation/L5209_minimal_cycle_seam_rank/_index|L5209 constructs an integer coboundary F]]
with F(x)-F(Tx)=2*(x mod 2)-1 on every internal edge and F(1)=0.
Writing H_i for source prefix weight and E=H_p, the exact rank

    R(i,x)=pF(x)+pH_i-Ei

drops by E on M, by zero on I, and by EL on D(L). This rank is
already implied by minimality. An edge-count argument or a telescope
of these equalities cannot contradict it without additional arithmetic.

With Delta F(a)=F(a)-F(a-1), the source boundary gives the proved identity

    E = sum_(i:e_(i-1)=1) Delta F(n_i-2) - sum_(i:e_(i-1)=0) Delta F(n_i-1).

A nonpositive upper bound on this sum for the hypothetical closed source
would settle the target. That bound is open. Generic monotonicity and
unit gradient bounds are false on actual unit trajectories below 10000:

| x | 6 | 7 | 8 | 26 | 27 | 28 |
| --- | --- | --- | --- | --- | --- | --- |
| F(x) | -2 | -1 | -3 | -4 | 12 | -3 |

Local continuation also fails even when all balanced lengths are allowed.
At the genuine unit prefix starting with source label 28, take x=27.
A match is impossible because the parities differ. The trajectory of 27
has no balanced positive-length prefix: it reaches 1 after 70 shortcut
steps with height 12, and subsequent heights alternate 12 and 13.
The balanced prefixes of 28 end exactly at 17,13,10,8. Every such
deletion would place output 27 above the new source. Its terminal heights
are -3 and -2, so later repetitions add no candidates. Thus (28,27)
is dead for this local rule. Since 28 is in the terminal basin, this
is not a countercycle; a forcing theorem may still use the global
exclusion of that basin.

## Literal controls and the plus-three assumptions

For the unit map, T(n)<=2^(2*(n mod 2)-1)*n, with strict inequality
at odd n>1. Thus a balanced path starting above 2 strictly decreases
its endpoint. Internal peaks require separate checks. The same strict
contraction holds for positive s when every odd input exceeds s, so it
does not distinguish unit cycles from the offset-13 repair by itself.

The 5x+1 path 83->208->104 is balanced in the +/-1 sense and expands.
Its multiplier violates the plus-three endpoint inequality. The 3x-1
controls retain balanced contraction but have negative injection and
2^p-3^k<0. Neither satisfies the full unit source assumptions.

Using native terminal weights ell*e-kappa gives these exact graph results:

| Map | Source minimum | (ell,kappa) | Vertices | Edges | Output |
| --- | --- | --- | --- | --- | --- |
| 3x-1 | 5 | (1,1) | 19 | 30 | no positive winding |
| 3x-1 | 17 | (1,1) | 636 | 1203 | four copies of the cycle through 5 |
| 5x+1 | 13 | (5,2) | 512 | 1206 | three copies of the cycle through 17 |
| 5x+1 | 17 | (5,2) | 344 | 921 | no positive winding |

The native rank calculation is consistent with these surviving least
nonterminal controls. The algebra is not a generic cycle exclusion.

The rational unit cycle through 19/5 satisfies the endpoint inequality
and still has infinite binary tails. The cycle through 5/7 has E=0
and first growth ratio 11/5>2, violating the integer lower bound n>=1.
Both fail the integer graph domain. The full lattice calibration retains
these distinctions explicitly.

## Exact remaining link

[[theory/models_computation/L5212_balanced_seam_supplier/_index|The compatible-loop supplier]]
is open and equivalent to the cycle target by minimality and vacuity.
The longer-block example advances the construction beyond a complete
pair obstruction, while preserving the original integer map and size.
It does not reduce the remaining universal assertion to a known theorem.

The next concrete question is whether the full unit source equations
force compatible hits among the long-block lattice regions, or a signed
bound on the boundary sum. The nonempty/empty same-source regions are
an initial test: a local hit count alone fails, while the combined
schedule succeeds. A useful continuation must exploit the cyclic source
relation, rather than impose false rank regularity or assume a target.

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The exact endpoint formulas are tested on all 8194 word/phase inputs
through length nine and on 316 bounded integer starts across four maps.
The word normalization is tested on 2401 positive-excess word pairs
through length six. No census success rate is used as a premise.

The [[research/models_computation/finite_binary_carry_surgery/global_height_seams|global-height variant]]
allows output seams above the source label while retaining every output
phase below M. It repairs an entire strict-graph failure, preserves the
integer consumer, and has exact bounds for a fixed number of matched runs.
The [[research/models_computation/finite_binary_carry_surgery/boundary_cancellation|boundary-count calculation]]
explains why a logarithmic envelope merely reproduces the rank identity.
