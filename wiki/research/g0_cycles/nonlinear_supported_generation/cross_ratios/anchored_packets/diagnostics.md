---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/diagnostics
desc: "Exact finite panels for local split conditions, signed endpoint closure, paid half-state returns and mixed block identities."
tags: []
sources: []
created: 2026-10-28T15:32:45Z
updated: 2026-10-28T15:32:45Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/diagnostics

***

These are finite tests of the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|ordinary cyclic-source sketch]],
not an unbounded closure theorem. The
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/_index|retained evidence]]
reconstructs all exact inputs. Every native source keeps its original
offset; every ordinary path remains a path. All standings are author-recorded.

## Local splitting does not force gap one

For a sorted quartet let (U,V,W) be the primitive positive triple
with U+V=W. A positive ordinary candidate requires, up to swapping
U,V, the exact triple (3x,1,3x+1), with x odd and prime to 3.
The necessary local pattern is 2 dividing W and exactly one factor
3 in one noncrossing summand. The following table counts distinct
four-element subsets of the stated complete state sets. The paths
stop at their first 5; the native state sets are full cycles.

| source | quartets | U=1 or V=1 | local pattern | both |
| --- | ---: | ---: | ---: | ---: |
| ordinary path 27 | 101270 | 1136 | 7209 | 103 |
| ordinary path 2639 | 270725 | 1902 | 19712 | 245 |
| native offset 137 through 41 | 91390 | 497 | 7574 | 64 |
| native offset 313 through 47 | 211876 | 1422 | 16037 | 189 |

The native rows test the ordinary local pattern, not native acceptance.
The path 27 includes an initial input divisible by 3. Conditional
frequencies in this overlapping-quartet panel are about 0.845%-1.429%,
not an independence model. Even paid factors do not fix the gap:
(5,23,35,103) on path 2639 gives (51,49,100), with the correct
2/3 pattern and all factors on S union {2,3}, but native gap 49.

For four inputs prime to 3 with two in each nonzero residue class,
the two same-class pairs form one matching with product divisible by 9;
the other matchings are 3-units. Thus its reduced 3-excess is at least
two, excluding an eligible ordinary row of either sign. This exact
residue obstruction does not supply the required gap at other primes.

The constant-run obstruction in L9109 is tested on native words
(1^(k-1),b), with b the least positive integer making their full
conductor positive, at k=4,7,12,20. All 1,35,495,4845 quartets,
respectively, fail eligibility. The k=4 case is offset 47 through 65.
The proof covers arbitrary nonconsecutive choices in a single run;
it does not cover mixed-exponent source states or added anchors.

## Signed second layers

The fifteen shared-anchor native sources are offsets and starts

    5: 19,23,187,347;
    13: 131,211,227,251,259,283,287,319;
    29: 11,3811;
    61: 235.

Start with the full source and accepted anchor 1. A generation takes
every quartet of the current pool, admits only literal rows paid on
the original support, then completes paid endpoints. With the four
positive-ratio orientations, fourteen sources are fixed immediately.
Offset 61 through 235 adds -55->-13->11->47->101, starting from
(367,469,605,1459) with triple (61,104,165); the next generation is
fixed and no new cycle appears. Including the two negative orientations
adds -1 in offset 5 through 187 by (187,427,643,1327), triple (2,3,5).
It adds no further cycle; the other fourteen panels have no further
additions from those orientations. These fixed points concern only
this operation grammar, not all supported arithmetic.

Without adding free anchors, the complete two-generation comparisons are

| source | positive-input pool sizes | signed-input pool sizes |
| --- | --- | --- |
| offset 137 through 41 | 40,47,52 | 40,51,68 |
| offset 313 through 47 | 49,69,92 | 49,94,194 |

Offset 137 has seven extra positive signed-pool inputs:
31,43,67,133,169,385,1261. Offset 313 has 24. Both signed and unsigned
pools contain the known target cycles (1,35,121,125) and (11,173,13),
respectively, and their source cycles, with no further cycle in the
computed pool. Neither final pool is asserted to be a full closure.

Signed split transport has explicit witnesses:

    (-119,5,65,155) -> (U,V,W)=(93,137,230), row 31->115 at d=137;
    (-2755,425,785,1001) -> (159,313,472), row 53->59 at d=313.

All four parents are in the corresponding accepted two-layer process;
all endpoint primes are on its frozen source support. The actual
(v2,v3) charges are (1,-1) and (3,-1). The nested summand remains
exactly the native offset: this successful transport is not an
ordinary unit-gap supplier or a proved monotone decrease of that gap.

## Two anchors and actual return graphs

With anchors -1,1 the ordinary path 2639 has 40 rows of exponent
1 or 2; 26 half-candidates are prime to 3 and nine have both
endpoints paid. For path 27 the counts are 34,21,11; that source
panel includes its ineligible initial input. Two complete generations
give pool sizes 43,75,106 for path 27 and 54,129,302 for path 2639.
The only detected cycles are {1}, {-1}, and {-7,-5}. These terminal
generation counts are truncations, not full-closure certificates.

Among accepted half-seeds, first returns for path 27 are
11->17, 17->13, 23->35, 35->53, 61->23, 77->11, 83->125,
125->61. The seeds 13 and 53 reach 1, while 289 reaches the
unaccepted row at 217. For path 2639 the return edges are
11->17, 77->11, 83->125, 107->161, 133->11. The seeds 17 and
161 reach 1; 125 reaches unaccepted row 47 and 289 reaches
unaccepted row 217. An unaccepted row can have a paid input but an
unpaid successor. Neither finite return graph has a nontrivial cycle.

Changed-clock matches nevertheless occur. Target 77->29->11 has
word (3,3), whereas source 155 to 23 spans 26 edges. The E*x=F
formula of L9110 has

    E=-4349738613312, F=-674209485063360, x=155.

Target 133->25->19->29->11 has word (4,2,1,3), whereas source
265 to 23 spans 40 edges. Here

    E=-495959270310505645056,
    F=-131429206632283995939840, x=265.

They are actual paid matches, not variable-source identities or cycles.

## Bounded whole-block search and controls

For source words over {1,2} of lengths 1 through 10, all positive
target compositions with the same length and sum were checked against
the half-boundary carry identity. Only constant source words matched.
This is a finite statement, not an arbitrary-length obstruction.
Allowing all positive source letters, but requiring first letter 1
or 2, lengths 2 through 8 and sum at most 20, gives mixed hit counts
0,2,11,51,229,907,2540. L9110 uses only its five exposed identities,
not the completeness of this search. The exact rational maximum
certificates saved by the checker contain all source and target lines,
the domain endpoint, their intersections and the positive margins.

The closed native two-tile example in L9110 introduces unpaid primes
179,197,997,1223,12263,22441,82837,94349,102983. Its normalized
ordinary values are not integer cycle evidence. The ordinary block
through 2507 instead shows integer matching with unpaid 47,53,179,353.
Both failures are preserved; neither is a cyclic-source cover theorem.

The changed-conductor controls, with K=Y_z R_v+X_v R_z and
D'=X_v X_z-Y_v Y_z, retain

| source | K | D' | integral? |
| --- | ---: | ---: | --- |
| native 3x-1 through 17 | 12 | -1 | yes, target 5 |
| 5x+1 through 13 | 12 | 3 | yes, target 17, unpaid primes 17,43 |
| offset 47 through 65 | 9072 | 13 | no |

The all-six anchored control graphs retain native M5 and M17 and
the M17-to-M5 construction, the corresponding negative ordinary
cycles, F13 and F17 and their free components {-1} and {1,3}, and
only {1} on the positive ordinary control. Anchor endpoint completion
is included. No count/excess premise or universal constructor is
inferred from these panels.
