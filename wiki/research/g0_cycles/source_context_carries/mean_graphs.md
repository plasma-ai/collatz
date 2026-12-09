---
name: research/g0_cycles/source_context_carries/mean_graphs
desc: "Charged mean transport, raw dual rigidity, and complete finite failures of positive-mean recurrence repairs."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/source_context_carries/mean_graphs

For each specified source, enumerate every equality

```text
x_i+x_j=x_k+x_l
```

on four distinct phases with equal multisets of first exponents. This
is the complete two-element-subset part of the L12549 code: every
deeper count is below its band width. Pair sums keyed by the exponent
multiset enumerate all such relations, with opposite signs identified.
Refine each one by its actual contexts to its first nonzero carry, and
follow every resulting distinct stripped input exactly.

On the bad 40-phase source of the selection tests there are exactly four such
relations. All four give the same stripped input 911499921524701,
whose ratio to c exceeds 18 and whose actual orbit exits below c after
19 rows. Thus minimization over all four-phase relations on this source
does not repair immediate smallness. On the other retained relation40
source there are eight relations, all producing its one subunit input.
The guard17 and graph306 sources have no such relations; they are not
ordinary sources satisfying the counting premise.

For the 94-row ordinary open orbit of 1789722051, use its actual suffix
through 1 and then the known constant continuation at 1. The complete
same four-phase enumeration gives 99 carry occurrences and 41 distinct
stripped inputs. Every input reaches 1. Its smallest input is 1 itself:
the relation with positive phases (17,43) and negative phases (27,79)
has a first carry -486=-2*3^5. This is a complete local failure of the
minimum-carry repair, not a cyclic ordinary counterexample. Global
closure is still a necessary missing premise.

relation_selection.py checks these enumerations and trajectories. A
finite orbit cap fails as unresolved; it is never a success condition.

## Charged means

[[theory/g0_cycles/L12551_charged_pair_mean_transport/_index|L12551 identifies the charged four-phase carry with an actual pair-mean iterate]]. On the large-carry 40-phase source this mean leaves the entire source interval at row eight. Hence no positive convex mean representation of any cardinality follows that same path within the source interval. Recurrence remains unpaid.

## Odd-cardinality means

To repair the pair mean's loss of parity, use an odd number r of source
states, repetitions allowed. If their mean Y is integral, it is odd.
When all next exponents equal e, the mean Y' of their successors is
also integral: averaging gives

```text
2^e sum y_i = 3rY+rc,
```

and 2^e is a unit modulo r. The integral successor mean is odd because
r and every summand are odd. Thus S_c(Y)=Y' with exact exponent e.
Changing to another representation of the same integer mean is allowed;
the actual next value remains unique.

The test is stronger than this synchronized construction. For fixed r
it includes EVERY integral r-term source mean, repetitions allowed,
and puts an edge Y->S_c(Y) whenever the actual successor is another
vertex. It does not require a representation sharing the next exponent.
The source cycle is included by repeating one source value r times.

The finite functional graph is exhausted by following every vertex
until exit, a previously completed component, or a repeated vertex.
All cycles and their actual exponent ranks are then known. The results
are:

| Source | r | Integer mean vertices | Immediate exits | Cycles |
| --- | ---: | ---: | ---: | --- |
| bad40 | 3 | 3326 | 2271 | only the original rank-(24,24) cycle |
| bad40 | 5 | 205384 | 184299 | only the original rank-(24,24) cycle |
| graph306 | 3 | 1321474 | 959112 | only the original rank-(179,179) cycle |

The five-term bad40 test enumerates all 1086008 multisets before taking
integral means. The graph306 three-term test is complete because its
source values are units modulo 3, and a triple has integer mean exactly
when its three values have the same residue modulo 3. All 1321474 such
multisets have different sums. mean_graph.py reconstructs the full
sources and checks these graphs under optimized Python.

These are complete finite failures of the stated native graph suppliers.
They do not exclude other cardinalities, signed combinations, an ordinary
source-specific theorem, or a construction leaving the source interval.

## Five-term switches

[[theory/g0_cycles/L12552_raw_unit_gcd_relation_mass/_index|L12552 supplies raw unit-gcd rigidity below coefficient mass five]]. For two exponent-one source rows the exact identity is

```text
3x_i+2x_(j+1)=3x_j+2x_(i+1).
```

This is a five-term multiset identity, not a signed subset relation.

The repair suggested by L12552 is to use the actual five-term identities above. graph306 has 127 exponent-one phases and 8001 pairs of them.
Exactly 1633 identities have an integral common mean; these means are
distinct, and 1583 are not original source states. Thus the repair has
many genuine new integer vertices, not just repeated source points.

The enlarged test includes every integer weighted two-point mean

```text
[p x_i+(r-p)x_j]/r,       1<=p<r,
```

for denominators successively 3,5,7,9, together with all source states.
It allows actual edges between different denominator families. This
includes all the integral five-term switches. Each finite graph is
exhausted by exhaustive component walks:

| Denominators included | Vertices | Immediate exits | Cycles |
| --- | ---: | ---: | --- |
| 3 | 48170 | 23408 | only the source |
| 3,5 | 83401 | 39152 | only the source |
| 3,5,7 | 121591 | 56335 | only the source |
| 3,5,7,9 | 194811 | 92054 | only the source |

This rules out the tested finite repair even though it includes all
8001 identities where integral, arbitrary weights in the stated range,
and actual edges beyond synchronized representations. It is not the
complete five-term graph on graph306, and is not a claim about all
denominators or all signed means. five_switch.py also reconstructs an
exact integral dual with entries -1,+1 for one sharp identity.

The switch identity retains the controls. For 3x-1 through 17 its
adjacent-one switch has mean 25, an existing source phase. With
multiplier 5 the corresponding weights are 5 and 2, cardinality seven;
on the cycle through 13 it has mean 33, again a source phase. The
native offset-five sharp example likewise has mean 31 on its original
cycle. No identity alone forces strict descent.

## Post-mortem

The minimum-carry repair fails locally even after all four-phase choices
are used. The charged case has an exact literal mean interpretation,
but its actual path can leave the entire convex source interval. Odd
cardinality repairs the parity issue and produces honest literal edges;
complete finite graphs still need not have a second recurrent component.
The unit-gcd argument explains the lack of small-arity switches, and its
sharp five-term repair supplies new vertices but no new cycle on the
retained guarded source, even after the stated enlargement.

Thus the attempt has progressed past formal nonvanishing to an exact
local consumer and has decided against using these finite positive-mean
graphs as a native-uniform recurrence supplier. It has not converted
the ordinary code relation into a useful literal return. A future repair
must supply a genuinely ordinary, full-G=D selection argument, or a
compatible source-conditioned signed construction which can leave the
convex interval and still pay recurrence and strict rank. The prior
exact signed-prefix/carry formulations already state that latter unpaid
equation; no new universal signed decoder is asserted here.

The next useful mathematical input is a rule that retains the ordinary
source basin or closes a strictly smaller literal component while
replacing a base-landing carry. The tests here say exactly what such a
rule must add: size order, code counts, positive means, and the universal
five-term row identity do not alone provide it. A larger fixed catalog
without that additional constraint would leave the same gap.

L12549 and L12550 still give the conditional all-source nonzero-carry input
and its completed finite bridge. GAP19-U, and the other registered
whole-target suppliers, remain open. No assertion has changed their
strength: the complete least-source selector is still target-equivalent,
and no independently confirmed K result or proof of L526 is claimed.
