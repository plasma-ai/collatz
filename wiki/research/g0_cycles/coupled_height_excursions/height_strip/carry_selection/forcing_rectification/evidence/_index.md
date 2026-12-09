---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence
desc: "Exact source, crossing, fold, carry-edit and finite-path checks with complete declared cells and bounded larger censuses."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/main.py

The default checks use integers and fractions and exit nonzero on
failure, including under Python optimization. Dependencies are the
repository's tools package, Python standard library, and a C++17 compiler
supporting 128-bit integers (GCC or Clang, available as c++, clang++ or g++).
The full check takes a few minutes; `--quick` omits only the two
larger bounded paired-path censuses described below. It retains
the nine complete word cells and every exact counterexample and
correction check. No cached output is evidence.

The retained assets/fixtures.json contains the two empty-half-cell
source words, the same-forcing 5063 target, and the ordinary-U
counterexample. The checker reconstructs all values from the
words. It enumerates all 6 and 12870 half words, all legal height
choices in both strip boxes, and every state and edge of the
finite ordinary-S graphs. It checks the full signed correction,
target equations, positivity, valuation and primitive periods.
The 5063 strip is fully enumerated to check uniqueness.
Repeated unit fixed-point words with t=1,3,5 calibrate successful
ordinary reconstruction; they explicitly fail the primitive-source
and strict rank premises of the open problem.

Finite interface checks include all distinct donors from 1 to 64
and cuts 0 through 7, the complete carry counterexample,
the full splice correction at forcing 1,59,2741 for odd donors
3<=x<y<=25 and heights from -3 through 3,
the three-state unit transition on every rational source phase
through two denominator periods plus 128 bits, and ordinary
unit segments matching those profiles at K=8,32,128.
Named negative-unit, 3x-1 and 5x+1 cycles are reconstructed
exactly, with their multiplier and forcing retained.
Inverse switches are checked for successors 1 through 99,
alpha 1 through 6 and strip bound H from 0 through 6.

The switch-point lift and size counterexamples, conductor-twist
calibration, two norm identities and complete t=5,a=8,d=499
word count are also recomputed. These are deterministic input
witnesses; their discovery searches are not prerequisites.

The checks support the finite statements in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs|binary and inverse repairs]] and
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/formal_limits|formal limits]] and illustrate
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900]]
and [[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_index|L7901]].
Their general proofs are on the claim pages. This is author
evidence, not independent verification and not evidence that
the open supplier L7902 holds.

The additional input `assets/joint_sources.json` retains the
five ordinary-S control words, the complementary denominator-125
and denominator-251 words, the internal-switch word, and the exact
finite cell domains. The words were selected by finite source-word
searches; their discovery searches are not needed for verification.
All coordinates are reconstructed from the cyclic numerator.
The helper `util/joint_sources.py` uses actual-forcing coordinates;
`util/arithmetic.py` keeps its source profiles in unit scale.
The distinction is explicit at their interface.

The ordinary-U refutation in
[[theory/g0_cycles/L7904_ordinary_u_denominator_descent/_index|L7904]]
is checked by a complete census of odd minima bounded by 6220
and 7985. The bound comes from the exact necessary inequality
2^a m^t<=(3m+d)^t, checked at its two adjacent endpoints. All
22 listed finite unit cells and their full source cells are
also checked by that reduction; this proves only those finite
exclusions. No external orbit-convergence premise or arbitrary
trajectory cutoff is used.

Every legal boundary choice on the five ordinary-S control words
is checked against the exact nonzero lift of
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903]].
The forcing-2617 internal-switch target is checked at every phase,
including its nonzero endpoint residue. The ordinary finite
crossing escape is reconstructed from its dyadic branch residue
and checked edge by edge; it is not mistaken for a closed source.

`util/finite_correction.py` enumerates every R_0 in each of the
nine finite positive boxes specified in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|the bounded construction]].
For each accepted canonical row it checks all positive integer
edges, exact valuations, the signed twisted seam, full conductor
identity, nonzero quotient, both primitive ranks, disjoint odd
values, and every binary column through the terminal zero carry.
The table's counts and selected 5063 and 2617 targets are
recomputed. Full diagnostic arrays need not be retained as cached
outputs because the input words determine them.

`util/seams.py` checks the midpoint, integer bracket, returned-sum
and exchanged-seam witnesses and all named cycle controls.
`util/seam_census.py` covers the nine complete word cells in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|exchanged-seam account]],
including all positive representatives, with no bound on starting
values. The general cylinder theorem
[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_index|L7905]]
has its own algebraic proof; these checks illustrate it and test
the separate open assertion L7906.

The two slower checks in `util/path_census.py` cover respectively
the five specified cells with both odd inputs at most 1000001,
and 1500000 paired traces with odd initial cores below 1000 and
initial height from 1 through 6. The latter first checks termination
of those finite input orbits, then tests every odd-length exchanged
seam before the two odd cores coincide. These finite input domains
are explicit limitations, not bounds on all possible sources.
The default run checks both; `--quick` reports their omission.

The input assets/rectification_repairs.json retains the local carry
witnesses, the declared crossing/cycle cells, every reported finite
count and the least-edit 2617 target. The source words themselves
remain in the two earlier assets. These are mathematical inputs
and expected recomputed conclusions, not cached success output.

The helper util/crossing_shift.py checks the crossing identities on
all control profiles, the rational floor/first-letter distinction,
the finite-path exchange defect and the named sign/multiplier controls.
It recomputes the six complete minimum censuses and nine complete
crossing-word cells in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift|the crossing account]].
Ordinary U and full D are tested separately.

The helper util/absolute_fold.py checks the periodic fold, all constant
shifts in their complete finite ranges, and every positive target word
for 59,2741,5063,2617. It retains signs and denominators in all cyclic
equations. Ordinary accepted targets are checked for all terminal
carry columns, original ranks, nonzero charge and both endpoints
of internal switch intervals where applicable. The 42 local fold
cases through H=14 calibrate the general
[[theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_index|algebraic obstruction]].

The helper util/carry_rounding.py is an elementary replay of the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|interval and marginal counterexamples]].
It reconstructs the complete finite marginal class at alpha=(2,2,2,1,1),
including vertex, edge and closed-walk counts for window lengths 1–4.
It checks all unordered row pairs through seven bits for the
[[theory/g0_cycles/L7909_binary_window_label_ambiguity/_index|block lemma]],
and calibrates the determinant-two matrix for
[[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_index|the source-flow obstruction]].
Those finite calibrations do not replace the general proofs.
The same module exhausts all canonical target words in the four
small control cells, checking minimum agreement costs 22 and 16
and their selected full ordinary targets. No discovery solver is
needed. Every finite check in this module runs also with --quick; only the
two large bounded path censuses described above are omitted.

The input `assets/quotient_bounds.json` retains the exact finite
domains, counterexamples, selected targets and expected conclusions
for the quotient and correction-bound checks. It is mathematical
input, not a success log. Source words are read from the earlier
assets. All displayed conclusions below are recomputed by main.py;
they also run with --quick and under Python optimization.

`util/normal_form_quotients.py` checks all 29907 words in the six
declared calibration cells for
[[theory/g0_cycles/L7911_positive_equal_total_half_words/_index|the universal half-word cut]],
the signed conductor identity, the nonzero-source neighborhood
counterexample, rational affine coefficients, and 186 signed dyadic
inputs for the continuous 2-adic formula. It reconstructs the nine
[[theory/g0_cycles/L7912_ordinary_ternary_quotient/_index|ternary source seeds]],
their literal-edge counts and all relevant good-edge-preserving
scales in the small cells. It checks full target equations,
finite carries, primitive ranks and both internal-switch endpoints.
The helper `util/normal_form_transport.py` rebuilds the source-edge
and rotation graph on all seven ordinary-mode controls. Its closed-walk
consistency checks do not claim a number of independent graph cycles.

`util/thirding_bounds.py` checks the stable-thirding defect identity
on all nine source rows and the explicit unit family, every positive
target word and every dyadic scale relevant to the stated strip
minimum, and all possible initial values for the finite shadow
counterexamples at radii 1,2,4,8,16. It checks both integer-amplitude
intervals, the selected block repair, the restricted minus-map
complement identity and its valuation-boundary failure. The first
tests of an infinite-family identity are accompanied by its algebraic
proof; finite sampling is not asserted to prove the family.

`util/finite_unit_bounds.py` checks the unbounded local defect family,
the exact narrow-quotient counterexample and every finite returned-sum
pair with odd starts at most 100001, odd t<=61 and the stated necessary
a,H bounds. It continues after odd cores coalesce and stops a path
only on reaching 1 or the declared t bound. All 338 matches, including
six coalesced cases, are reconstructed with full carries and seam
identities. This bounded result does not establish universal non-reversal.

The input `assets/complete_bounds.json` retains the forcing-general box
counterexample, its exact nine ratios, and the finite domains and counts
for the complete-bound checks. The source word was found by composition
search; verification reconstructs it directly and does not need that search.
The helper `util/complete_bounds.py` checks all 12870 target words and all
ordinary source and target equations, primitive ranks, signed charges and
finite terminal carry columns. It recomputes the optimal ratio 122/105 for
[[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_index|the source-box refutation]].

For [[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|the envelope theorem]],
the same helper enumerates all target words for the eight small fixtures
59,2741,149,49,151,5063,2617,4371895, checks zero-anchor domination and
exact coordinate maxima, and retains every ordinary target inside the
inclusive enlarged bounds. At 125 and 251 it checks all extreme words and
500 deterministic samples each, not every target. The proof is general;
sampling only tests the implementation. The exact minimum-floor check uses
integer bisection and descent, with no floating-point comparison or assumed
convergence beyond its finite input range. The conditional gcd floor also
uses the separately retained L46 dead inequalities; its evidence is run by
the command on that claim's card.

Three C++ helpers are compiled into a temporary directory under ignored
output/ and run sequentially by main.py, including with --quick.
`util/box_calibrations.cpp` exhausts every primitive changing-height full
word in (7,12), (9,15), (7,13) and every possible ordinary odd forcing class.
For a word with least forcing d0, the classes are g|D with gcd(d0,D)|g;
d=lcm(d0,g) realizes each, and box geometry is invariant under scaling d.
At g=D, q=0 supplies the trivial fitting target. The other exact counts
are stated in the complete-bound account. All arithmetic fits 64 bits in
these declared cells; the program rejects other cells.

`util/complete_seam.cpp` enumerates ordinary odd starts and matches the
exact (H,k) keys. The Python driver derives all ten (17,27) cutoff ceilings
as exact fractions before checking the complete census through 17778253:
117 seams, zero reversal and no overflow guard. The C++ check tests
20*abs(k)<=7*abs(delta) for every match in this cell, and Python reconstructs
the equality witness, so the maximum ratio 7/20 is exact. Floating-point
diagnostic output is not used to certify it. The proof connecting this
finite enumeration to the whole cell is
[[theory/g0_cycles/L7916_finite_seam_start_bound/_index|the numerator maximum and start-bound argument]].

The same matcher rechecks 144 seams in (41,65) with starts at most 2000001,
and zero in (147,233) with starts at most 10000001. These are bounded probes.
`util/crossing_slice.cpp` exhausts odd 3<=y<=10001, 3<=H<=10 and all odd
0<u with 3u+1<2^H, starting x=2^H*y+u. All 1680000 pairs reach 1 in at
least one channel within 151 steps, using 45111919 paired steps; no odd
returned exchanged-valuation seam occurs. Zero capped paths and zero
arithmetic guards are required. This is a finite first-crossing slice,
not an arbitrary-source or all-seam exclusion.

All new checks run in quick mode as well as full mode. Both modes retain
all carry boundaries and all new declared finite domains. Compiler failures,
overflow guards, incomplete paths and failed counts produce nonzero exit.
The evidence supports these finite and author-proved statements only;
it does not establish L7902 or universal L7906.

The helpers `util/cyclic_compatibility.py`, `util/packet_repairs.py` and
`util/factor_sources.py` check the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility|cyclic compatibility account]].
They use the retained source words, all positive half words in the stated
small cells, every declared modular class, and exact rational event times.
The eight-cell factor matcher regenerates all matched necklaces and asserts
the finite table; summaries are not word lists. Wrapped blocks, complete
doubling orbits, full source seams, both internal endpoints and positive
path vertices are retained. All checks run in both full and quick modes.
The claim-local entry points for L7917 and L7918 run these affected checks
without rerunning unrelated earlier evidence.
