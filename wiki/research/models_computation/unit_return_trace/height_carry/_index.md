---
name: research/models_computation/unit_return_trace/height_carry
title: "Height and carry boundaries for literal unit returns"
desc: "Restricted cycle exclusions, exact wide rational witnesses, and the unresolved signed boundary separator."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Height and carry boundaries for literal unit returns

[[research/models_computation/unit_return_trace/_index|..]]

[[research/models_computation/unit_return_trace/height_carry/evidence/_index|evidence/]]: Exact count certificates, wide witness inputs, and actual-height carry-chain checks.

[[research/models_computation/unit_return_trace/height_carry/limitations|limitations]]: Counterexamples to anchored ranges, mixed products, trace substitution, and separate arithmetic tests.

***

The target is exclusion of every nonterminal positive integer Collatz
cycle. The argument excludes explicitly bounded word and height classes.
Its literal unit carry lift is exact, but the finite complex has zero trace
on every control. A signed, phase-correlated height-boundary separator for
the remaining words is open. Closed claims have author-recorded standing,
without independent review or a whole-target proof claim.

## Definitions and complete implication

For a primitive positive odd cycle use 2^a_i x_(i+1)=3x_i+1, r phases,
A=sum a_i, D=2^A-3^r>0, h=min x_i, M=max x_i, s=log_2(3),
epsilon=A-rs. Extend W_(j+1)-W_j=s-a_j by W_(j+r)=W_j-epsilon.
Its full cyclic range Delta is the largest range on all cyclic windows
of length at most r, endpoints included. One anchored cut is different.

1. A hypothetical primitive cycle supplies the positive integral odometer
   x=L^(-1)1 and literal original-unit return. Full dyadic thresholds and
   phases are retained. The finite small-start certificate gives h>=1025.
2. Distinct odd integer phases following the same length-l word have an
   endpoint difference at least 2*3^l. The cycle product, a maximum-to-minimum
   arc and the retained effective measure give M<174*2^Delta*r^(143/10).
3. Unique-minimum word counts, a continued-fraction finite certificate and
   a block tail exclude Delta<=11/10 at all r. The local-height form excludes
   log_2(M/h)<=1403/1280. Those finite remainders are completely closed.
4. Long agreement runs exclude every one-exchange mechanical word. Integer
   packing supplies square-root edit and disjoint-edit scopes. A local-range
   extension and narrow sorted-phase cover have their stated hypotheses.
   [GAP 1] These classes do not cover arbitrary words.
5. The exact lattice lift retains all integer carries. Its weighted phase
   determinant is independently derived. An actual-height cubical completion
   makes addition a chain map, but is acyclic and nilpotent. Negative-exit
   closure consumes the zero anchor; unsigned influx saturates; centered
   transport cannot return by the vertex identity. [GAP 2] A signed boundary
   correspondence retaining fixed height and original input is missing.
6. Every pair valuation-size inequality, even with the tested determinant
   prime, admits exact wide rational profiles above the height floor.
   [GAP 3] No correlated word/lattice estimate excludes the original-unit
   zero class for every remaining dyadic production-three word.
7. Such an exclusion would contradict the hypothetical cycle and prove the
   target. The missing implication is neither proved nor refuted here, and
   has not been shown strictly weaker than the whole target.

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|The native finite complex supplies the literal firing starting object]].
[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|The uniform ceiling supplies the factor-separation horizon]].
[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_index|The minimum-split bijection supplies the count and valid block bound]].
[[theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_index|The low-range and ordinary-height exclusions include every finite remainder]].
[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|The specified edit classes have complete exclusions at their stated lengths]].
[[theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion/_index|The local-range extension allows growing global range under an additional local hypothesis]].
[[theory/models_computation/unit_return_trace/L8163_ordered_phase_cover/_index|The sorted-phase argument gives a mechanical cover when M<=2h+1]].

## Original input, height, and controls

In outgoing convention (Ly)_i=q_i*y_(i+1)-m*y_i put Lambda=L^(-1)Z^r,
G=Lambda/Z^r, x=L^(-1)(c1)>0 and u=[x]. For a dyadic positive-three
word the original denominator is D/gcd(D,C_w). A unit return requires
u=0. Using the order d of u closes rational phase orbits but is not a
unit return. Actual height is y_i<=H, not floor(y_i)<=H.

The terminal cycle, rational 19/5 and 5/7, both production-five cycles,
three minus-sign cycles and production-three threshold-ten cycle remain
controls. Integer spacing, the positive-three small-height certificate and
the full dyadic exponent count are exactly where the non-target controls
are distinguished. The carry identities hold for them all and therefore
are not a separator.

| Object | terminal | 19/5 | 5/7 | production five A | production five B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original-unit phase trace | 1 | 0 | 0 | 3 | 3 |
| Finite actual-height relative trace | 0 | 0 | 0 | 0 | 0 |
| Unsigned incoming negative-core flux | 1 | 5 | 5 | 3 | 3 |

The phase trace follows from the weighted determinant
(1-z^d*t^(dx))^(|G|/d), independently of stable-state fixed-point counts.
The actual upper-face counts use width H+1 in the zero phase and H in
all other phases. They are unsigned exits, not a signed trace formula.

[[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_index|The carry map, determinant, finite complex and face terms are proved together]].
[[theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_index|Terminal and rational controls locate the failures of the boundary repairs]].
[[theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_index|Two 306-phase rational witnesses retain full local equations while passing the pair and prime tests]].

## Exact broken link and possible replacement

The absent input is an independently controlled signed boundary term or
word/lattice estimate forbidding u=0 for the remaining nonterminal dyadic
production-three words. The all-coordinate cube enlargement is not asserted
to consist of legal firing cubes. Its first failure occurs before any
gluing to legal-prefix or native-cube complexes.

The repairs have specific costs: negative-exit invariance kills the zero
anchor; positive-height truncation kills absolute homology; centering radices
moves the boundary origin; inverse translation resets the input; unsigned
influx becomes the same regular translation. This does not prove a barrier
for every relative construction. It explains why these constructed repairs
do not supply the missing information.

A possible replacement is a successor-rank cover with several monotone
exponent blocks. Its narrow first case at M<=2h+1 and its binary rational
test through length 16 are complete. No wider cover or consequent repeated
factor bound is proved. A height-conditioned residue transfer is another
candidate, but the baseline fixed-strip prime test has occupied zero fibers
and an explicit pair/prime survivor. A stronger proposal must specify new
height/residue correlations without replacing integrality by rational balance.

[[research/models_computation/unit_return_trace/height_carry/limitations|The failure record states each counterexample's scope and the missing repair input]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The executable evidence reconstructs the certificates and exact witness words]].
