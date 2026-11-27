---
name: research/g0_cycles/coupled_height_excursions/evidence
desc: "Exact coupled-height claim checks, integer zero-return evidence, full-conductor macro tests and positive letter-transfer controls."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T10:22:00Z
---

# research/g0_cycles/coupled_height_excursions/evidence

[[research/g0_cycles/coupled_height_excursions/_index|..]]

[[research/g0_cycles/coupled_height_excursions/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/evidence/main.py`.
The same command with `python -O` keeps every obligation active.
It exits nonzero on failure through the shared `tools.Checker` harness.

## Required inputs and ownership

`assets/control_words.json` retains the five rational control words and all six
forcing-59 words. Their source is the changing-height evidence in
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`;
the successful padded fixture specializes $u=1,z=2,B=(1,1,1,1,1,1)$.
These are exact mathematical inputs, not cached success output.

`assets/zero_pump_witness.json` retains an explicit prefix, repeated block,
suffix, and endpoint data. Direct replay needs no search log. The repeated
height arrays omit their ending height and the suffix includes the final
height, so concatenation agrees with the corresponding exponent arrays.
The code rechecks every difference division and the two full inverse source
lifts. The mathematical role and limits are in [[theory/g0_cycles/L2104_zero_height_reference_bound/_index|L2104]].

`assets/recursive_pair_control.json` specifies the B runs of the finite
coverage counterword and both positive grammar controls. The code rebuilds
the literal rational source and performs complete reverse-grammar tests;
no cached orbit or search verdict is required.

`util/checks.py` and `util/regrouping.py` implement integer and `Fraction` calculations. SymPy is used
only to enumerate the finite divisors in the zero-offset fold test.
Each claim entry point selects its own named suite; this research entry point
also runs contextual controls and bounded tests of the stronger real-reference
bound and the remaining global repairs.

## Declared checks and limits

| Suite | Coverage | Logical role |
|---|---|---|
| L2100 | Two normalized decompositions on all retained words; conductor denominators; all 35 counterfeit target words and all $(3,5)$ target words | Exact checks of identities and countermodel scope |
| L2101 | 856 consecutive blocks, length 1 through $t$, at every half cut of the five fixtures; nonzero-offset integer realization; 6825 unchanged complements | Complete-block identities and local gluing failure |
| L2102 | Difference paths of length at most 5, heights 3 through 7, initial odd $r\le(2^{H_0}-1)/3$, intermediate $|U|<100000$ | 315 qualifying cases, including 15 exceptional numerator cases; not a universal finite reduction |
| L2103 | Exceptional cone states through height 12, successor heights through 13, and three specified integer lifts | Arithmetic checks of the universal prose cone proof |
| L2104 | All 325 steps of the compact witness; exact strict rational inequalities and a full 518-bit integer lift | Finite certificate refuting exactly the reference-at-one assertion |
| L2105 | Least and next representatives for the specified 5-, 7-, and 325-step paths | Checks of the residue consumer, without uniform source coverage |
| L2106 | 641 actual guarded returns, 164 through zero; least and next pump lifts at 0, 1, 2, 16, 64, 128 repeats; exact rational rounding failure | Tests of the ordinary integer cone proof and its necessary lattice premise |
| L2107 | Literal maps; uniform tail certificates for both grouped families; finite Euclidean base; the declared $k\le64$ and $k\le40$ diagnostic ranges | Arithmetic below the explicitly qualified L328 premise |
| L2108 | The compressed word in `assets/bounded_run_counterword.json`; exact 180-term logarithm intervals; constant difference and seed tables | Counterexample to every-cut numerator size dominance, without materializing its period |
| L2109 | 1365 recursive pairs and 26603 positive closures with powers 1 through 5; both centered identities; two exact uniform tails | Checks the recursion invariant and universal prose proof below the qualified L328 premise |
| L2110 | All 912 rational phases of the source with B runs $(12,14,16)$; every cyclic cut and two-run split; complete reverse power grammar | Finite certificate refuting rational coverage with integer U; ordinary S fails |
| Controls | Both sign controls, three negative cycles, both multiplier-five cycles, forcing 59, $(329,41)$, $47\to49$, rational zero passages | Identifies missing hypotheses |
| Zero-offset folds | Every positive divisor of $DS_i$ at every half cut of each of the five fixtures, followed by exact numerator decoding | Exhaustive for those words and zero offsets only |
| Repeated pump | Exact geometric formula and reference-at-three endpoints for all repetition counts; least and next lifts at 0, 1, 16, 64, 128 repeats | First test directed at repeated zero loops; one family only |
| Actual integer returns | 135000 starts in the domain stated in the diagnostics, each stopped after at most 100 steps | Finite test of the stronger, unproved real-reference-at-three bound |
| Seed interval | All seven states of the ordinary $639\to911$ light-value increase | Refutes unrestricted seed-return descent, preserving the L2106 guard |
| Letter moves | Every nonnegative half cut of all five fixtures, all words within two unit transfers; complete target cells at $(5,8),(9,15),(10,16),(11,18)$ | Full additive subgroups do not imply a positive target with zero residue |
| Separated macros | B-run lists $(13,14)$, $(13,14,15)$ and $(13,14,13,14,13,14,13,14,15)$ | Exact first tests of a full numerator bound; no uniform interleaving or primitive-period claim |

The universal proofs of [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]], [[theory/g0_cycles/L2101_excursion_affine_boundary_equation/_index|L2101]], [[theory/g0_cycles/L2102_changing_height_floor_return/_index|L2102]], [[theory/g0_cycles/L2103_positive_height_small_endpoint_return/_index|L2103]] and [[theory/g0_cycles/L2105_local_integer_return_residue/_index|L2105]]
are their author-recorded prose arguments. No evidence run promotes their
standing or proves the global selector.
The same applies to L2106. The conditional proofs of L2107 and L2109 retain
the published source qualification of their L328 input; their arithmetic
evidence proves no transcendence estimate.
