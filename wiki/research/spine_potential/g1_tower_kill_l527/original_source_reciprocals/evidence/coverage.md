---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/coverage
desc: Exact fixtures, checked clauses, enumeration limits and executable module map for the reciprocal evidence.
tags: []
sources: []
created: 2026-10-28T01:41:14Z
updated: 2026-10-28T05:32:18Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/coverage

This driver recomputes finite exact checks associated with L3885–L3889 and L3599, including the related prefix constructions. It
supplies author calculations, not an independent examination or an asymptotic
proof. The dependencies are Python's standard library and the repository's
tools.Checker and tools.evidence_parser. Integer and Fraction arithmetic are
exact; no numerical optimizer or external data is used.

From the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py
    uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py --outdir tmp/reciprocal-evidence-optimized

There is no reduced --quick mode: every invocation runs the same complete
finite scope. The driver reports 24 exact coefficient minima, 164 lower-moment
circuits, 270 determinant-two progression minima, and 243 additional complete
reciprocal lifts. --verbose prints every individual obligation.
A complete run normally takes a few seconds.
All mathematical failure paths remain active with python -O and end with a
nonzero exit; exhausted enumeration caps fail explicitly.

## Exact inputs

util/fixtures.py contains the shared base input specifications; the additional
fixtures below are specified in their corresponding modules. For multiplier
a, O means (a*x+1)/2 and E means x/2. A segment includes its entire initial
run of O letters and the listed shallow word.

| Fixture | Reset depths | Shallow words | Multiplier | Initial bank |
| --- | --- | --- | --- | --- |
| Unit | 6, 7, 8, 9 | E, E, E | 3 | CRT |
| Shallow | 18, 33, 48, 63 | (EOO)^7 E, (EOO)^14 E, (EOO)^21 E | 3 | CRT |
| Core-one | 24, 25, 26, 27 | EEOEEOOEEOEEOEEEEEE, repeated three times | 3 | CRT |
| Seed-seven | 3, 1, 1, 1 | E, EE, EEE | 3 | 1 |
| Signed cycle | 2, 2, 2, 2 | E, E, E | 3 | -1 |
| Quinary cycle | 2, 2, 2, 2 | EEE, EEE, EEE | 5 | 1 |
| Unit-six | 6, 7, 8, 9, 10, 11, 12 | E repeated six times | 3 | CRT |

The CRT source is deterministic: with full cumulative clocks N,S and toll B,
take the least positive representative of (2^N-B)*a^(-S) mod 2^(N+1), then add
that modulus until it is prime to a. Each fixture retains its original source,
all cumulative clocks, and every ordinary letter. The Unit source is
497502103; the Core-one source is
162657483236542321863490658886224282742037. The seed-seven normalized second
edge has exponent increment zero, so that control extends beyond a strict
positive-increment hypothesis. The signed fixture corresponds to the 3x-1
cycle; the quinary fixture uses 5x+1. These are controls, not positive 3x+1
counterexamples.

## Checked clauses and module mapping

| Module and entry | Finite scope and obligations |
| --- | --- |
| fixtures.build, arithmetic.toll | Complete ordinary itineraries, odd banks, affine rows, and every compatible negative first-hit prefix for multiplier 3. Unit-six is also used by the positive-power, weighted and quadratic suites. |
| interpolation.run, test, lattice_test | Six base fixtures: exact divided differences, moments, primitive barycentric residues, dyadic clock and outside denominator, captured source-one root, zero Loewner minor, positive-source bounds and shifted Cauchy determinant where applicable, and the three-pole two-row image calculation. Includes the seed-seven root and explicit 5→7→10→5 signed-map control. |
| cross_ratios.run, fixture, gap | Unit, Shallow, Core-one: graph/Plücker and marked cross-ratio identities at sources M, M+modulus, 1, 7, 13/5; shifts 1,2,4,16; full ordinary words including the last odd run; shadow-lift depths 2,3,8,64; signed/quinary identities and seed-seven zero. |
| prefix_lift.run | Source 27 through its first hit at 1, followed by 2,1,2,1: every original-source lift step, anchor t=33 of depth 6, the stated tail depth and charge inequalities, J=0, and the unchanged original source 28 and odd clock. |
| adaptive_residues.run, rank_two_minimum, rank_three_minimum | Six base fixtures × 3/4 poles × bank/outside-denominator lattices = **24 exact minima**. Checks integral lattices, nonzero images, full residue content, reduced outside denominators, paid heights, source-norm bounds, original-source affine root, and the direct coefficient-box searches for all three controls. Rank two enumerates all bounded image classes; rank three enumerates the exact containing Euclidean ball. |
| scope_pins.check_quoted_outputs | Recomputed Unit paid minima 1232368997940368 and 4769100763989; the Unit four-pole vector, bank weights and image 2^-27; all Shallow/Core-one height and paid-height bit counts; every seed-seven image 5/32. These pin quoted outputs without extending any search. |
| lower_moments.circuit_tests | All supports of size r+1, for every r=1,…,k: four four-pole fixtures each have 6+4+1=11 circuits; Unit-six has 21+35+35+21+7+1=120. Total **164**. Checks moments, nonzero image, primitive omitted-bank product, exact height, source valuation and multiplicative paid ratio. |
| lower_moments.guards, run | Centered-square-plus-one guards at L=1,2,3 and X²+7 on all five circuit fixtures; odd-content control (a,b,c,M)=(5,1,8,5); varying-source exponents 2,4,8,16,32; captured-root padding for M=1,5,7,13,497502103 and (a,c)=(1,1),(5,8),(12,64),(21,12). |
| lower_moments.split_power, norm_padding, residues_for_numerator | First four circuit fixtures, with j in the deduplicated set {4,16,64,N_k,2N_k,2 bit_length(M)+8}: exact split-norm identities, the exact integer padding minimization, primitive content, source bound, and complete nonzero reciprocal lift. |
| checking.require, main.main | Shared explicit Checker failures, exact suite coverage, output routing, final exit status. |

The arithmetic helper minimize_one_parameter and exact row reduction/LLL
preserve the exact enumeration algorithms. The retained caps are 10,000 LLL
steps, 100,000 rank-two image classes, and 1,000,000 rank-three enumeration
nodes or interval radius. Crossing a cap fails; it cannot certify a minimum.

## Outputs and limits

The only disposable products are thirteen JSON files: one for each of the twelve
suites and scope.json. They go to output/ beside the driver by default, or
to the explicit --outdir. All 24 minima include their full integer vectors,
contents, exact images, original clocks and enumeration metadata. The circuit
output retains every order's support count and best efficiency. Inputs are executable constants, never cached success output.
No helper reads or executes another source file at runtime.

These finite sources need not belong to one orbit. No calculation here
excludes one fixed positive integer orbit whose pd depths tend to infinity,
and no success asserts an independent-review tier. The source-norm and
captured-root gaps remain mathematical gaps; a finite paid minimum or positive
guard does not close them. The quinary and signed controls remain outside the
positive 3x+1 target.


## Positive-prefix and moving-window controls

Every row keeps the same original integer while its weights, quadratic form or
pole support vary. The complete coefficient content is computed before the
source valuation or ordinary coefficient norm is measured. The value called a
gain is computed from the exact ratio 2^nu/||G||_1; logarithms are display only.
The reciprocal costs are retained separately: a direct polynomial consumer is
not required to pay a pole lift it does not use.

The additional complete fixtures are:

| Fixture | Reset depths | Shallow words | Multiplier | Original source |
| --- | --- | --- | --- | --- |
| Moving-fast | 6, 9, 13, 19 | E, E, E | 3 | Deterministic CRT bank |
| Seed-27 prefix | 2, 5, 1, 2, 3, 4, 1 | E repeated six times | 3 | Initial bank 7, corresponding to the ordinary seed 27 |
| Long-gap | 6, 7, 40 | E, E | 3 | Bank 525286556649367 |

The long-gap fixture has cumulative clocks (0,8,49), so the last earlier clock
is N=8 and the last increment is K=41. Its entire 55-letter word is replayed,
including the final 40 odd steps. This is a single finite ordinary realization,
not an infinite H1 witness. Moving-window replay also includes each final odd
run. The other controls use the complete ordinary prefixes in fixtures.build.

| Module | Checked finite scope |
| --- | --- |
| prefix_costs.full_lift | For every one of the **243** additional lifted numerators, scale the complete original pole set, remove full transformed-polynomial content, compute the least all-prime pole multiplier by exact LCM, and verify integral primitive residues. Compare with the separate rational-residue construction, the recovered primitive numerator, the original-coordinate multiplier and the actual source image. Zero pole evaluations are allowed; zero source values are not silently discarded. |
| quadratic_optimum.run | Unit, Core-one and Long-gap, with complete outside-three toll factor 1. Enumerate every L from 0 through v3(Delta), every root of -2 modulo 3^L, and both B parities. This gives **54,190,26** progression minima, respectively (**270** total). Minimize the exact signed coefficient norm on each unbounded integer progression using discrete convexity. Check complete content, binary parity, actual source valuation, equality between the finite-class ceiling and the achieved primitive ratio, and the full reciprocal lift of each optimum. The signed B in [-32,32] replay is supplemental, not the completeness argument. |
| quadratic_optimum.constant_branch_controls | **Six** finite regressions with U=X+1 and V=9X+1, moduli 1,2,17 and residues 0,1. Here P(-1) is constant; no center division by a-b is made. The helper retains that constant in the norm maximum. These controls do not claim general input coverage. |
| short_reset_precision.run | **13** adjacent original-prefix pairs in the five positive lower-moment fixtures; every B in [-8,8], for **221** parameter instances. Check exact v2(content)=B mod 2 and primitive source precision 2N+1 or 2N-1. At a short reset check high-source precision; at a sufficiently long reset check failure. Where the complete toll gives a triangular basis, compare the complete old and shifted polynomials for z in [-4,4]. |
| quadratic_prefixes.run, inverse_form | **35** complete quadratic comparator lifts: five positive fixtures each use the unweighted adjacent form, a low-precision control, a positive near-monomial source-power control, and the determinant-two form at L in the deduplicated set {0,floor(limit/2),limit}; add one weighted Core-one comparator, two signed/quinary algebra controls and two Long-gap determinant-two controls. Check inverse Gram parameters, full conductor/content, determinant/discriminant identities, original-source congruence, and full reciprocal cost. |
| quadratic_prefixes.direct_content_tests | **3031** primitive positive Gram forms over the five positive fixtures and two signed/quinary controls: 1<=A,C<=8, AC>B^2, gcd(A,B,C)=1. Check content divisibility by 2 Delta^2 and 2 Delta(AC-B^2), and the exact discriminant identity. |
| quadratic_prefixes.d23_branches | Unit and Core-one at L in {0,floor(limit/2),limit} and r in {0,K+1,2K+2}; Long-gap at L in {0,limit}, r in {0,42}. Lift every root branch of -23 at 2 and 3 and minimize each signed CRT progression exactly. There are **105** fully lifted branches and **22** selected raw-norm minima. On Long-gap, D=2 misses the high-source branch while every requested r=42 D=23 branch reaches it after full content. Norm, conductor, residues and actual reciprocal image are all retained. |
| positive_weight_cone.selftest, minimum | Compare the floor-sum optimizer with exhaustive enumeration for every 1<=q<=34, every 0<=x<q and weights (1,1),(1,3),(3,1),(7,11): **2380** exact positive-cone minima. Also check the exact height q at q=3^100, x=-1 and unit weights. |
| positive_weight_cone.run | **28** full weighted lifts over the five positive fixtures and the seven-bank ordinary Seed-27 prefix. Use degrees in the deduplicated set {2,largest even degree<=k}, each internal adjacent pair and the full available leading-coefficient ternary order. Check the exact least positive weighted height, complete content, derivative content divisor, source nonroot, valuation and full pole lift. |
| joint_precision.exact_content_tests | **15360** prime-content comparisons: six primitive affine pairs, degrees 1,2,3,4,6,8,9,10, positive weights A,B in [1,8], and primes 2,3,5,7,11. Compare the local formula with the full coefficient gcd; common weight content is retained. Add **18** signed/quinary local comparisons. |
| joint_precision.run | Unit, Core-one and Seed-seven at three available ternary orders and r in {0,2K,2K+8}: **27** exact positive-cone lifts. Add **six** positive unit-coin constructions at the explicit threshold and 16 further bits. Check both original congruences, exact positive coin multiplier, complete content and norm, source precision, finite source envelope, the unit-coin saturation identity, and full reciprocal cost. |
| prefix_powers.run | **24** complete positive-power lifts: five positive fixtures, degrees {2,largest even degree<=k}, weights 1 or 7, with or without exact binary alignment. Add **15** positive weights jointly chosen by source/content CRT at extra source precision 1,8,24. Check full derivative content divisor, unweighted binary and ternary content, exact source and pole valuations, the adjacent-power bound, the exact binary residue price, and all inert-prime residue prices for primes below 1000. Every row retains the complete all-prime lift, not just those prime controls. |
| moving_windows.run | Six complete four-bank fixtures, every contiguous window with at least two poles: **36** windows. Check unchanged primitive barycentric directions, original/local image normalization, the original last binary clock, paid outside denominator, all maximal moments and the inserted original source root. The Moving-fast fixture additionally supplies **three** exact paid adjacent images and the affine polynomial whose root is the same original source. Seed-seven zero and signed/quinary algebra controls remain explicit. |

The all-integer-B optimizer's finite completeness relies on the stated
mathematical reduction for the toll-factor-one family. Its three fixture results
are calibrations, not an H1 estimate. The code does not prove L3598's cofinal
selector, supply an infinite positive integer H1 orbit, or bound the remaining
ternary root-distance/ordinary-norm quantity. Likewise, reaching a requested
source precision is not a claim of a useful paid gain. Neither a modular
solution nor a finite optimal numerator closes the target exclusion.
