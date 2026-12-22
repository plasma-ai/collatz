---
name: research/models_computation/ct_finite_orbits
title: Finite orbits of a bounded number of class transpositions
desc: |
  Arithmetic decidability for two individual class transpositions and
  Pi^0_2-completeness for each fixed count at least five. These results
  leave a gap at three and four generators.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-12-16T17:05:37Z
---

# Finite orbits of a bounded number of class transpositions

[[research/models_computation/_index|..]]

[[research/models_computation/ct_finite_orbits/coupled_headers|coupled_headers]]: Four individual class transpositions implement an exact mixed-base
instruction that retains a consumed run as digit history. Signed growth
reduces orbit finiteness to uniform halting; a universal scanner is missing.

[[research/models_computation/ct_finite_orbits/eight_generators|eight_generators]]: A two-phase FRACTRAN source controls the suffixes retained by a seven-row
floor-mask interpreter. Seven branch transpositions and a parity bridge
give Pi^0_2-completeness for every fixed count at least eight.

[[research/models_computation/ct_finite_orbits/evidence/_index|evidence/]]: Exact checks of the fixed-generator compilers, malformed states and signed
payloads; counterexamples to proposed seven-generator shortcuts; the
two-generator decision procedure; and smaller arithmetic families.
Finite checks supplement the proofs and do not establish undecidability.

[[research/models_computation/ct_finite_orbits/few_generators|few_generators]]: A three-generator graph family, restrictions on arithmetic ports, and a
finite-space construction. Two fixed oriented translations cannot provide
its undecidable endpoint event; four-generator affine alternatives remain.

[[research/models_computation/ct_finite_orbits/five_generators/_index|five_generators/]]: Five individual class transpositions suffice for Pi^0_2-completeness
of finiteness of every integer orbit. Four swaps and the source of
the fifth can be fixed.

[[research/models_computation/ct_finite_orbits/fixed_generators|fixed_generators]]: A reduction from FRACTRAN halting to finite orbits for twelve individual
class transpositions. Nine interpreter branches and three graph letters
give finite orbits exactly when the prescribed computation halts.

[[research/models_computation/ct_finite_orbits/four_generators|four_generators]]: Two exact four-generator families reduce orbit finiteness to arithmetic
iteration: two endpoint maps on finite chains, or one affine map between
opposite corners of finite rectangles. Their universal simulation is open.

[[research/models_computation/ct_finite_orbits/four_thirds|four_thirds]]: An explicit triple has only finite integer orbits exactly when the
Dubickas--Mossinghoff 4/3 map terminates on every positive integer.
The equivalence includes the negative half-line and the exceptional points.

[[research/models_computation/ct_finite_orbits/nine_generators|nine_generators]]: Eight interpreter branches and one parity bridge give Pi^0_2-completeness
for every fixed generator count at least nine. A reserve counter bounds
malformed components while ceiling division removes the failed-bit branch.

[[research/models_computation/ct_finite_orbits/seven_generators|seven_generators]]: A finite carry quotient and a modified mask reset isolate possible
seven-generator reductions. Exact counterexamples show why the remaining
phase guards cannot simply be discarded.

[[research/models_computation/ct_finite_orbits/six_generators|six_generators]]: Five guarded translations search for a divisible geometric sum.
One parity swap turns them into six class transpositions. Deciding
finiteness of every orbit is Pi^0_2-complete for each fixed k >= 6.

[[research/models_computation/ct_finite_orbits/two_generators|two_generators]]: A complete arithmetic decision procedure for two individual class
transpositions. At most two internal routing patterns reduce the orbit
question to one partial affine map or four restricted four-step maps.

[[research/models_computation/ct_finite_orbits/two_sheet_program|two_sheet_program]]: An exact three-transposition family contracts finite helper components
to four guarded arithmetic instructions on two states. The all-integer
correspondence and growth are proved; a universal source encoding is open.

[[research/models_computation/ct_finite_orbits/uniform_generators|uniform_generators]]: A uniform-halting reduction uses nine interpreter branches and one parity
bridge. A nonnegative clock bounds all predecessors of a terminal vertex,
giving Pi^0_2-completeness for every fixed generator count at least ten.

***

[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47(a) asks whether three given individual class transpositions generate a
group all of whose integer orbits are finite]]. The number of individual
transpositions is essential: two involutions expressed by arbitrarily long
words do not meet the restriction.

[[research/models_computation/ct_finite_orbits/five_generators/_index|The five-generator proof]]
uses a single class transposition for a carry and a transfer.
The [[research/models_computation/ct_finite_orbits/five_generators/fixed_target_family|one-parameter construction]]
keeps four swaps fixed. Only the target of the fifth changes, and
removing any one swap leaves only finite orbits. The claim card
[[theory/models_computation/L14008_five_transposition_finite_orbits/_index|L14008]] records both results.

[[research/models_computation/ct_finite_orbits/six_generators|The six-generator proof]]
tests divisibility of successive geometric sums. The first successful
index identifies a counter instruction. Five translations implement the
search, and one parity swap makes each translation a single canonical
class transposition. This yields
[[theory/models_computation/L14007_six_transposition_finite_orbits/_index|completeness for every fixed count at least six]].

[[research/models_computation/ct_finite_orbits/eight_generators|The eight-generator
argument]] uses seven arithmetic branches and a parity bridge. Two phase
primes make the retained mask suffix safe: after a finite prefix, every
infinite run would follow the original first-applicable instruction sequence.
A positive floor mask permits the interpreter to omit suffix clearing. The
argument includes all malformed counter states, signed payloads and zero,
and proves Pi^0_2-completeness for every fixed count at least eight, the
statement of the claim card
[[theory/models_computation/L13480_eight_transposition_finite_orbit_completeness/_index|L13480]].

[[research/models_computation/ct_finite_orbits/seven_generators|The seven-generator
attack]] retains a finite carry quotient and a plus-one mask reset. The
quotient still needs a single-progression guard, while reset and restoration
shortcuts admit explicit growing paths for halting sources. These results
explain the limitations of that particular seven-generator approach.

[[research/models_computation/ct_finite_orbits/nine_generators|The nine-generator
argument]] uses eight arithmetic branches and a parity bridge. Ceiling
division of the program mask combines failed one-bit tests with zero-bit
tests. Redundant counters make the combined guard a single arithmetic
progression. A reserve counter confines malformed invariant sectors to finite
components, while a clock bounds predecessors in the valid sector. The
reduction proves Pi^0_2-completeness for every fixed count at least nine.

[[research/models_computation/ct_finite_orbits/uniform_generators|The ten-generator
argument]] gives a separate construction with globally disjoint guards.
Every work configuration halts or reaches a valid simulation, and the clock
alone bounds all predecessor components. It does not require a reserve or
the division into consistent and inconsistent invariant sectors.

[[research/models_computation/ct_finite_orbits/fixed_generators|The prescribed-input
construction]] uses the same nine-branch interpreter with fuel, a turnaround
and an input connector. Its twelve individual transpositions have only finite
orbits exactly when one specified FRACTRAN computation halts. It requires no
assumption about the other source computations.

[[research/models_computation/ct_finite_orbits/two_generators|The two-generator
argument]] gives a complete decision procedure. There are at most two internal
endpoint-routing patterns for either matching. Adjacent patterns reduce to
one partial affine map; opposite patterns for both matchings reduce to four
restricted four-step maps. Each map is decided by divisibility and congruence.
The claim card
[[theory/models_computation/L13481_two_transposition_finite_orbit_decision/_index|L13481]]
records the decision theorem.

For two generators a and b, the cyclic subgroup generated by ab has index at
most two in the generated group. Thus all group orbits are finite exactly when
all cycles of ab are finite. Finite order of ab is a stronger condition: the
finite cycle lengths may be unbounded. The decision procedure uses the
arithmetic of the residue classes to distinguish these possibilities.

Together the arguments put the least undecidable fixed input-list length
between 3 and 5. One generator has orbits of size at most two, and the
two-generator procedure supplies the other lower case. Splitting the
D swap in the five-generator proof covers every larger count.
These arguments leave three and four undecided.

The [[research/models_computation/ct_finite_orbits/coupled_headers|four-generator
coupled-header instruction]] and
[[research/models_computation/ct_finite_orbits/two_sheet_program|three-generator
two-sheet program]] give exact word and control operations. Their all-integer
graph correspondences are proved at author standing. Neither yet supplies
the universal source simulation needed to lower the undecidability bound.

At exactly three generators, the
[[research/models_computation/ct_finite_orbits/four_thirds|explicit 4/3 triple]]
has only finite integer orbits if and only if the Dubickas--Mossinghoff
termination conjecture holds. This author-recorded equivalence includes
negative integers and both exceptional payloads. It gives a concrete open
instance, with no undecidability conclusion for the family of all triples, and
is the claim card
[[theory/models_computation/L13482_four_thirds_triple_equivalence/_index|L13482]].
The [[research/models_computation/ct_finite_orbits/few_generators|few-generator
sketch]] develops a two-progression graph family, its restrictions on
arithmetic selectors, and a finite-space alternative to the budget interface.
The [[research/models_computation/ct_finite_orbits/four_generators|four-generator
families]] have explicit finite chain or rectangular helper components.
Their arithmetic quotient maps account for all signed inputs, and growth
reduces whole-component finiteness to forward finiteness. No universal
simulation in either family has been constructed.

The orbit formulation differs from
[[problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka
21.74's questions about cycles of a permutation given by a word]]. Here the
construction encodes an undirected transition graph directly, because the
generator orbits are its connected components.

These are research arguments, with their mathematical and verification limits
recorded on the individual pages. No claim tier or problem standing is changed
by this page.
