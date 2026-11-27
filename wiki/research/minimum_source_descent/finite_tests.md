---
name: research/minimum_source_descent/finite_tests
desc: "Reproducible finite tests of switching, pure scaling, native head incidence and source-zero reservoirs."
tags: []
sources: []
created: 2026-10-29T12:42:19Z
updated: 2026-10-29T12:42:19Z
---

# research/minimum_source_descent/finite_tests

***

These are finite author computations supporting the
[[research/minimum_source_descent/_index|minimum-source descent sketch]].
Their [[research/minimum_source_descent/evidence/_index|entry point]] rebuilds
the reported counts and witnesses. A positive cylinder is an admitted finite
case; an uncertified cylinder is not an infinite positive counterexample.

## Symbolic macro switching

For lookahead k, states are k-tuples of macros from {A,AB,ABB}. An edge
reads the first macro and shifts in a new one. Each state has map px+q_s,
with one common slope p. For a read word of data (N,O,C), the permitted
output carries are exactly those of length N and odd count O. The edge
equation is

```text
C_out = p C + 2^N q_next - 3^O q_current.
```

A root self-loop and a spanning tree express every q_s as an affine
function of p after selecting finitely many output carries. Every remaining
edge then either excludes that choice, leaves it free, or restricts p to a
finite exact set. The solver intersects these sets and checks every edge.
It imposes no denominator bound on p. Its full families at k=1,2,3 number
27,33,39, with no free slope and no 0<p<1. This is the complete tested
common-slope model. State-dependent slopes, clocks and source guards are not
covered by the null.

On {A,AB}, the seven contracting lookahead-one families are also checked on
3360 literal macro transitions, retaining the future bits needed by their
dyadic denominators. The paid-reservoir test regenerates three complete
positive controls: core B A^5 BBBBABBB at initial depth D=3 and price15/16;
core B A^9 BBBBABBB at D=5 and price5/64; core BB A^20 at D=15 and
price1/2. It also regenerates the lookahead-tie gain on the explicit core
BBAABAAAAAAABAABABAABABAABABAA at D=17 and price11/16. The checks
follow the whole source and donor histories and compare their original
clocks. No optimality of those D values is claimed.

## Pure-scaling chains

The decoder for D and odd count is exact. If D is odd, the first bit is 0
and the remaining deposit is (D-3^O)/2. If D is even and positive, the
first bit is 1 and the remaining pair is (D/2,O-1). At D=0 the suffix
is 1^O. A negative deposit or odd count rejects the word.

Initial states have 1<=a<=10 and odd 0<u<2^a. Successors permit
1-|R|<=a'<=10, including temporarily expanding integer scales. The exponent
e in u'=u3^e has lower bound -v3(u); O(R')=O(R)+a+e<=|R|+10 supplies
an upper bound. The deposit maximum 3^(|R|+9) supplies another exact
rejection. Thus the repaired test has no arbitrary cutoff on e.

For all 8192 length-14 words beginning with 0:

| Compiler | Words admitted |
| --- | --- |
| Fixed contracting class, a'=a and u'=u | 1636 |
| Any exit with 0<=a'<=10 | 5749 |
| Any exit with 1-|R|<=a'<=10 | 5749 |

The nested-tape diagnostic uses Python's deterministic Random(441), 120
tapes, twelve independently selected length-14 stretches per tape. Counts
use prefixes of the same tapes, not newly sampled tapes at each length.

| Stretches | Surviving tapes | A surviving path has reached scale 1 | No such merge yet |
| --- | --- | --- | --- |
| 1 | 73 | 56 | 17 |
| 2 | 62 | 57 | 5 |
| 3 | 58 | 57 | 1 |
| 4 | 57 | 57 | 0 |
| 6 | 57 | 57 | 0 |
| 8 | 57 | 57 | 0 |
| 12 | 57 | 57 | 0 |

Four paths with signed successor exponents are replayed on literal integers,
including the whole original and shadow clocks. The persistent formal
29/32 self-loop in the sketch shows why this plateau cannot be promoted to
universal chain extinction. Neither the tape rates nor the self-loop prove
admission for one infinite positive source.

## Deep-stretch head compilers

For [[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172]],
all 4427 length-14 positive certificates are replayed at d=42. Their savings
J-o have counts 3765,328,328,3,3 for savings 1,2,3,4,5. Every one of the
63 words of lengths 1 through 6 is compared against a complete inverse
search. The native minus potential is checked at 2<=k<=100000; the proof
of its inequalities is symbolic and does not depend on this finite range.

For [[theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_index|L12173]],
the denominator and odd/even bounds enumerate all candidate prehistories.
The 3765 length-14 words with no profitable zero-surplus head have the following exact
coverage of native residue cells:

| Q | Initial all-odd-run coverage | Coverage after the tail | Number of tails |
| --- | --- | --- | --- |
| 4 | 37/81 | 38/81 | 3765 |
| 6 | 337/729 | 349/729 | 3437 |
| 6 | 337/729 | 350/729 | 328 |

The d in each test is 3E+2Q. Comparing these tables for the same source
requires the stronger of the two bounds, not different realizers of the two
initial depths. All 3765 added Q=4 word-cell certificates and all 45508
added Q=6 word-cell certificates are followed on literal integers. The full
compiler is separately compared with complete inverse searches on 1296 and
11664 native cells, respectively, at tail lengths 1 through 5.

At Q=4 every surviving tail begins 01. Changing that initial 01 to 00
preserves its deposit and saves one odd bit. The additional family is
therefore the early head (64n-33)/81, independent of the remainder of R.
At Q=6 the cell n=637 modulo 729 distinguishes the 328 tails with an
odd-deficit-two alternative. The named tail-dependent witness in the sketch
pins its correct residue, price and offset.

A family-only test over every delta at each q=1,...,10 returns respectively
1,5,6,29,37,174,771,1068,4745,6657 forms. None has source guard
n=0 modulo 3^q. This is not an all-q theorem and does not apply outside
the normal form's depth hypothesis.

## Z9 head incidence

An exact bounded head catalogue enumerates every carry with at most K odd
steps and a profitable possible length. It is compared with brute-force
carry generation at K=6. On the full cylinder AAABB A^20, including
original-orbit targets and the expanding companion, K=9 covers
9666/19683 native residues and K=12 covers 269155/531441. The positive
control AAABABBAAB A^5 is fully covered. No equal-price smaller donor
appears within the corresponding available length/count catalogue.

Complete inverse searches, which bound even steps by the best remaining odd
clock rather than by an arbitrary depth cap, give these results:

| Complete input blocks | q=3, among n=0 mod 3 | q=6, among n=0 mod 3 |
| --- | --- | --- |
| AAABBAAAAAAAAAAA | 0/9 | 15/243 |
| AAABBABAABABBABB | 0/9 | 15/243 |
| AAABBABBABABAABA | 0/9 | 19/243 |
| AAABBBAABBAAAABB | 0/9 | 15/243 |

Here the budget is the input word's odd count plus q, and both the original
and companion endpoints are tested. The common q=6 residues modulo 729 are
45,60,141,159,180,222,273,303,330,384,465,507,546,627,708; the third
word also admits 114,123,360,615. The accepted affine donors are positive
even at the least source of each complete native cell. The solver is
cross-checked by brute-force enumeration of all possible short heads on 45
native cells. No native source cell is selected independently of its source.

For the 64 words AAABB followed by six arbitrary blocks, the q=3 search
on the nine residues divisible by 3 adds no cylinder beyond the eight
already admitting a word-determined head. For the 512 words AAABB followed
by nine arbitrary blocks, q=6 at n=0 modulo 729 adds none beyond the 64
already word-certified cylinders. These are finite nulls, not an infinite
Z9 obstruction or a minimum-confinement theorem.

## Two source-zero repairs

The exact word corpus in `evidence/assets/tail_words.json` consists of two
periodic controls and sixty finite tails. The controls append BB(AB)^50
and BB(ABBAAB)^17 to AAA. Random(420) supplies thirty words BB followed
by 36 selections from {AB,ABB,AAB}, then thirty words BB followed by 100
selections from {A,B}; each is prefixed by AAA. The file holds the words as
declared mathematical inputs, without cached verdicts.

The -1 source-zero reservoir searches tails V with |V|=|W| and
D(V)=C(W)+2^|W|. A compatible odd count gives the exact head
1^e V, price 2^e/3^q, donor 2^e n/3^q-1 and guard 3^q|n. This model
has no hit on any full word in the declared corpus. It has the explicit
positive control in
[[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_index|L12174's non-Z9 counterexample]].

Adding the native negative cycles through -5 and -17 and the companion
targets, through forty blocks of each word, produces one hit, at block 33
of the second free tail. Its price is 5*2^53/3^35. That cylinder already
has an earlier word-head certificate. The cycle's phase and full prehistory
are paid. Other negative integer paths are not classified by this model.

For positive integer formal basepoints, the incoming clock bounds the
basepoint below 7 for the original and below 10 for its companion. The
ordinary orbits of these finitely many integers are followed directly.
They reach the 1--2 cycle; deleting a repetition of that cycle improves
the head price, so first visits suffice within this model. The tests find
b=8n/9+3 on 9|n and b=2n/3+1 on 3|n. Both cylinders were already
word-certified. The companion's possible short half-integer basepoint is
explicitly outside this model.

These repairs have positive controls and paid native histories, but no new
word coverage in the declared finite tests. Their failure does not exclude
all source-dependent heads. The missing implication in the sketch remains
incidence for the same ordinary minimum, rather than existence of positive
realizers in many cylinders.
