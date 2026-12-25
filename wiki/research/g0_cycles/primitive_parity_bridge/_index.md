---
name: research/g0_cycles/primitive_parity_bridge
desc: "Quadratic reach, signed transport and literal closure obstructions for the open omitted-parity bridge."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-24T08:49:58Z
---

# research/g0_cycles/primitive_parity_bridge

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/primitive_parity_bridge/evidence/_index|evidence/]]: Exact checks for quadratic coordinates, signed transport, phase-gap repairs and full-conductor obstructions.

[[research/g0_cycles/primitive_parity_bridge/forcing_reconstruction|forcing_reconstruction]]: Full forcing and conductor tests for cubic modes, local reductions and conjugated target reconstruction.

[[research/g0_cycles/primitive_parity_bridge/norm_selection|norm_selection]]: Exact norm consumers, the corrected context divisor, bounded failures and their scoped repairs.

[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|phase_gap_closure]]: Literal phase-gap reconstruction, its successful controls, full-conductor obstruction and unresolved integer closing lemma.

[[research/g0_cycles/primitive_parity_bridge/selection_limits|selection_limits]]: Exact reach, signed transport, size and normalizer conditions that leave ordinary-source selection open.

***

The target is: a globally least primitive nontrivial positive ordinary 3x+1
cycle, ordered by its primitive odd-step count K, has both K and total
exponent A even. This is a missing source-coverage bridge, not a proof of
L526. The even-even integrality and forcing questions remain open even if
this bridge is proved. No strict-weakness classification is asserted.

The bridge is open. [[theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_index|L2384 gives a complete rational reconstruction]]
with original period 17 decreasing to 3, both at denominator five. The
[[theory/g0_cycles/L2389_quadratic_coordinate_reach/_index|full reach theorem]]
shows why membership alone supplies no ordinary closing lemma: with both
conductor orientations allowed, the reach is exactly q^(-1)O. This does
not exclude a source-conditioned selector. The
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|literal phase-gap repair]]
passes the named ordinary descents but has no proved uniform return
property. Its exact failure points and rational conductor obstruction
leave the integer-source implication unresolved.

## Editable proof sketch

1. Suppose a nontrivial ordinary cycle exists and choose one of globally least
   primitive odd period K. Its phases obey Delta*x_i=rho_i in positive odd
   integers, with Delta=2^A-3^K>0, A<2K and minimum at least three. Assume
   its totals are not both even.
2. [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 preserves the exact two arcs and full quadratic conductor]].
   Exactly one of the K, A and K+A clocks is even. Its half coordinates S_j
   lie in O=Z[sqrt(d)][1/6], d in {2,3,6}, and determine the original
   states. Their half-clock period is not an ordinary rank decrease.
3. [GAP 1: uniform selection] From this one ordinary source, use its full
   forcing to choose either a nonzero localized expression Gamma with
   J_6(N(Gamma))<1, or a coordinate T of one positive nontrivial literal
   rational unit-forcing target with primitive odd period k<K. In the second
   branch the construction must preserve O. Mixing phases, conjugating and
   explicit local reductions are allowed; arbitrary independent endpoints
   or a norm match do not qualify.
4. The strict-norm branch contradicts integrality: a nonzero element of O has
   positive integral J_6 norm. In the target branch, L2380 and the literal
   closure imply integrality because target denominators are both supported
   on six and prime to six. Positive nontriviality and k<K then contradict
   global leastness. These two consumers are proved; their common supplier
   in step 3 is open.
5. [GAP 2] The guarded square-root-two correspondence covers the
   constant-height K-even/A-odd subclass, but its positive odd-total cycle
   exclusion is open. The correspondence retains the original period 2r.
6. For odd gcd(K,A)>1, a rational trace offers another path. [GAP 3] varying
   odd mass needs a forcing-preserving reconstruction; [GAP 4] a constant
   odd mass sharing the reduced determinant needs additional ordinary-source
   divisibility. Signed periodic amplitudes are allowed, but their full
   prime-power integrality is a separate condition. These alternatives do
   not cover the coprime source case on their own.

The hardest open link is GAP 1. Its relation to the target's strength is
unknown. Directly excluding every omitted-parity source would be sufficient
but stronger than the least-source statement; no converse is claimed.

## What the tests decide

[[theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_index|A complete unit and conductor obstruction]] rules out reducing a
single half coordinate, even with arbitrary localized units and conjugation,
on a fixed rational source that actually has shorter targets. On that same
source, any nonconjugating O-linear combination also fails: the source and
target occupy opposite split-prime-five conductor components. L2384's mixed
fold changes the norm class and conjugation exchanges those components.

The [[research/g0_cycles/primitive_parity_bridge/norm_selection|norm-selection analysis]]
repairs the false context divisor and records the bounded pair and three-phase
supplier failures. Arbitrary rounding offsets are exactly
[[theory/g0_cycles/L2382_offset_norm_detection/_index|a test of existing nonintegrality]], not a uniform source argument.
[[theory/g0_cycles/L2381_rational_half_return_rank/_index|A rational-function intertwining barrier]] excludes a globally
intertwining coordinate formula with smaller odd period; it does not exclude
source-conditioned choices of a new word.

[[theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence/_index|The guarded square-root-two correspondence]] identifies the
constant-height subclass exactly, retaining its original ordinary rank.
Its odd-total cycle exclusion remains open. The
[[research/g0_cycles/primitive_parity_bridge/forcing_reconstruction|forcing and sign analysis]]
records the cubic character and localized sign failures, with their exact
rational and control scopes.

## Remaining construction problem

The mixed M/D identity S_(j+1)=(sqrt(6)/2)*S_j+1 retains real forcing,
but full module reach does not select a closed target. Passing to actual
integer phase-gap seeds fixes integrality at formation. Unequal exponents
then change their coefficients and additive defects; bounded values do
not keep those data in a finite state set. The required integer-only
closing lemma remains open.

[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|The long rational diagnostic has an exact conductor obstruction]]
even for arbitrary dyadic pair coefficients with the seed below the
current cycle maximum, arbitrary transients and repeated maximum
reductions. It is not a counterexample to the intended ordinary-source
statement. A new construction must give a literal-return identity or a
reanchoring preserving positive integer rows and original primitive
rank. The
[[research/g0_cycles/primitive_parity_bridge/selection_limits|selection analysis]]
records which transport, norm and size constraints apply, without promoting
their union to an impossibility theorem.

## Connections and controls

The [[research/g0_cycles/half_coordinate_integrality/_index|even-even half-coordinate analysis]]
has separate rational conductor factors. Omitted parity instead puts both
components into one quadratic coordinate. The restricted
[[theory/g0_cycles/L2900_changing_mass_trace_descent/_index|constant-mass trace descent]]
retains its own coprimality hypotheses. The
[[theory/g0_cycles/L2901_support_cover_obstruction/_index|positive synchronous-mixture obstruction]]
does not cover the signed coefficient map produced by Galois conjugation.
The [[research/g0_cycles/affine_reconstruction/_index|affine reconstruction analysis]]
explains why retained forcing and literal closure are separate obligations.
L1122's ideal norm and L2220's cyclic Smith quotient are contextual
comparisons, not a new supplier of an integer target here.

The natural controls are positive 3x-1 through 5 and 17, positive 5x+1
through 1,13,17, the negative 3x+1 counterparts, and the trivial cycle.
Their own signs and multipliers are used. The exact coordinate, conductor
and conditional-integrality statements accept all of them. No universal
sign-independent strictness or reconstruction selector is asserted. The
[[research/g0_cycles/primitive_parity_bridge/evidence/_index|retained evidence]]
replays their full words and all rotations.
