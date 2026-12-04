---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/lower_phase_tests
desc: Complete finite lower-phase scans on the deep and CRT banks, with a run envelope separated from an exact two-triple circuit optimum.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/lower_phase_tests

***

## Source and finite domain

For each tested prefix retain exactly

    q^P u_0+C=2^K v,

where C is the sum of the individually tagged original tolls with their signs.
Every scan uses this one source u_0 and every integer phase a from 0 through P.
The deep and CRT rows are reconstructed from the retained public constructors,
and the sign and multiplier controls keep their original charts.

The interval diagnostic covers all nineteen deep prefixes at s=12, both CRT
prefixes at s=8, all fourteen positive stair prefixes at s=8, and all eight
negative and five-map stair prefixes at s=8. The norm scan covers deep
prefixes 1,2,6,12,19; both CRT prefixes; the final fourteen-row positive
stair; and the final eight-row negative and five-map stairs.

## Run envelope, not a constructed optimum

For the last row of a prefix, inspect the terminal window

    [K_previous+bit_length(C_last), K).

At phase a, find the longest one-run and zero-run of q^a u_0-1 inside that
window, clipped to the finite source word. The signed-cut lemma bounds any
rewarded retained piece by a constant run plus one bit. The diagnostic
therefore maximizes the relaxed upper score

    (max(one_run,zero_run)+1-s)_+ - a/100.

This envelope can overestimate an actual representation, including by one
bit at a window boundary. No claim of simultaneous support/rank transport or
attainment of this relaxed maximum is made. An additional scan allows any
window above the previous clock and within the finite source word.

The arithmetic comparisons of these rational scores are exact. At the first
deep prefix the 512-bit literal run is present; the relaxed score is 495.88,
compared with literal value 494.88. At the second, literal source inventory
is only 214 bits and the best relaxed score is 192.76 at the literal phase.
For prefixes 3 through 19 the literal-phase runs have lengths 5 through 11;
the relaxed best scores across all lower phases are at most 7.95, against
literal ideal rewards 500 through 503. This is a finite comparison, not a
claim about every future H1 prefix.

At the first CRT prefix an actual 128-bit one-run is present at phase 31,
one below literal phase 32. Thus a lower phase really exists; it saves one
phase. The relaxed score is 120.69 versus literal ideal value 119.68.
Allowing any later window gives envelope 152.68 from a 160-bit zero-run at
phase 32. At the second CRT prefix the literal source run is 54 bits and
the best terminal-window envelope is 45.40. The positive stair and both
control scans are retained in full in the regenerated output. These
observations do not warrant the blanket statement that no lower phase is
favorable.

## Exact two-triple circuit optimization

At each phase a let X=q^a u_0 and choose R as the least signed residue of
-X modulo 2^K. Set Z=X+R. The full operation is

    (X,R,-Z),
    (q^(P-a)Z, C-q^(P-a)R, -2^K v).

Require all coordinates of both triples to be nonzero; degenerate choices
are excluded from this specified three-coordinate consumer. Both triples
sum to zero exactly. Normalize each by its own full gcd and retain all
outside factors. If H_1,H_2 are their heights and O_1,O_2 their outside
products, the complete epsilon=1/64 price is

    Phi_original -(63/64)log2(H_1 H_2)+log2(O_1 O_2).

Thus its minimum is obtained by maximizing the positive rational quantity

    (H_1 H_2)^63/(O_1 O_2)^64.

The evidence orders these quantities exactly. Leading-bit integer
enclosures give lower and upper rational bounds; overlapping bounds are
refined until disjoint, or until every original integer bit is retained.
Equality then terminates as an exact tie. No floating-point ordering is a
premise. Logarithms only display the winning price. The selected-subset
column in generated output is separately labeled diagnostic and is not
an exact optimization claim.

| Path and prefix | Exact minimizing phase in the declared scan | Displayed complete price |
| --- | ---: | ---: |
| Deep 1 | 11 | 11397.202056 |
| Deep 2 | 93 | 12218.020175 |
| Deep 6 | 274 | 15467.223705 |
| Deep 12 | 5 | 20373.478340 |
| Deep 19 | 321 | 26118.447193 |
| CRT 1 | 11 | 747.521745 |
| CRT 2 | 41 | 958.400484 |
| Positive stair 14 | 76 | 698.640050 |
| Negative stair 8 | 101 | 363.388910 |
| Five-map stair 8 | 11 | 464.092288 |

The winner's two full signed coordinate triples, primitive height product
and outside product are retained in regenerated output. All discarded phase
choices are reproducible from the fixed source and finite domain. This solves
the declared finite congruence and circuit-cost problem; it neither optimizes
over all possible signed corrections nor supplies a cofinal H1 price.

## Other retained finite controls

The three-vertex 3^53 versus 2^84 operation is treated in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/norm_and_cuts|the full source ledger]].
Both signs of its split are replayed. A diagnostic mixed-power box takes
1<=b<400 and a among the nearest integer to b log2(3) and its two neighbors.
Its ranked numerical output is only a finite diagnostic; the conditional
all-triples reward bound is L3873. The seed 21819 identity and 19<56 grouping
failure are exact. No multiplier power or second residual is discarded.
