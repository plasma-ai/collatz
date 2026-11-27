---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence
desc: "Exact source, correction, switch and finite-path checks, with complete minimum reductions and explicitly bounded larger censuses."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T12:05:14Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/main.py

The default checks use integers and fractions and exit nonzero on
failure, including under Python optimization. The only dependencies
are the repository's tools package and the Python standard library.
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
