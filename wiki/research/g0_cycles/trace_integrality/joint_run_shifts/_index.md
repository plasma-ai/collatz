---
name: research/g0_cycles/trace_integrality/joint_run_shifts
desc: "Whole-run polynomial factors and positive-inverse rank bounds give full-admitted signed examples while ordinary selection remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:10:20Z
---

# research/g0_cycles/trace_integrality/joint_run_shifts

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|evidence/]]: Deterministic exact replay of run-shift rank inequalities, complete profile domains, full certificates and bounded least-source tests.

[[research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles|full_profiles]]: Complete simultaneous-prefix and whole-pair tests preserve full source modes and expose the separate rank and admission constraints.

[[research/g0_cycles/trace_integrality/joint_run_shifts/period_projection|period_projection]]: Signed period projection has exact fifth absorption and full-source repairs, while ordinary selection and coprime coverage remain open.

[[research/g0_cycles/trace_integrality/joint_run_shifts/supply_limits|supply_limits]]: Exact denominator transfer and bounded grammar, size and two-term lattice tests leave the ordinary signed supplier unresolved.

***

The target is L526 through a lower nonfixed positive ordinary return in
the original rank (primitive odd period, maximum). All statements and
checks here are author-recorded. Changed-forcing successes and
counterexamples do not decide the ordinary existence quantifier.

The [[research/g0_cycles/trace_integrality/segment_filters/_index|full-source virtual-filter construction]]
supplies the complete polynomial integrality consumer. The operation here
keeps whole legal runs together: individually illegal prefix changes may
combine into a legal word, and their charges acquire useful factors.
[[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|The positive cyclic inverse gives an exact rank region]]
without assuming that the target is integral. It also gives a sufficient
region determined by the terminal peaks of selected source runs.

## Current argument and the missing input

1. Choose a least nontrivial ordinary source. Keep its ordered integer
   rows, full D=2^A-3^K, primitive period K, and maximum M. Then K<A<2K.
2. Select whole maximal one-runs and lower their prefix heights by one.
   The resulting word is literal and positive. Its full actual cofactor
   is constructed by the cyclic inverse; no separately soluble modes or
   assumed integral target are used.
3. For a selected run (p,r), its numerator difference has factor
   H_r(Y)=(Y^r-2^r)/(Y-2). Actual integrality is the simultaneous charge
   equation in L2674, modulo the complete D at ordinary forcing.
   [[theory/g0_cycles/L2668_virtual_filter_descent/_index|The virtual-filter consumer]]
   additionally requires full source support and coefficient/evaluation
   denominators prime to D. These conditions are checked independently
   in the fixed-source constructions; scalar admission alone does not
   imply them.
4. L2674 proves strict maximum decrease if every selected run ends at
   a source value below (3M+2b)/4. More generally its exact coordinate
   inequalities characterize the strict-maximum region of this family.
   [[theory/g0_cycles/L2675_complementary_run_rank/_index|Complementation does not supply rank]]:
   two fully admitted complementary selections can both increase M.
5. [GAP: ordinary joint selection.] Derive a nonempty legal profile from
   the actual ordinary rows which cancels all required charges and lies
   in a proved rank region. For pair shifts the common factor removes
   at most gcd(D,5); the ordinary residual D/gcd(D,5) still has to be
   paid. No universal existence theorem is proved.
6. [GAP: source coverage.] Some changed-forcing sources have no strict
   target even in the full tested run neighborhood. An ordinary source
   outside that neighborhood's range needs another legal operation or
   a source-arithmetic exclusion. General cofactor profiles and
   cross-density returns keep their separate admission and rank gaps.
7. An admitted positive literal target with smaller primitive period,
   or the same primitive period and smaller maximum, contradicts
   leastness. This implication is proved; it does not supply a target.

The unrestricted supplier is equivalent in strength to the target; no
independently confirmed strictly weaker keystone is claimed. A statement about
only the specified run family has narrower coverage, which remains an
open proof obligation.

## What the tests establish

The [[research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles|complete joint-profile tests]]
give 49 full-safe candidates among 243 period-30 pair-shift profiles,
12 with smaller original rank. The low-peak criterion certifies one
of the six admitted left-only profiles without inspecting its target
maximum. It also certifies 31 full-safe selections at the period-34
source. These filters can have negative coefficients and escape the
positive zero-union construction.

The rank and admission failures remain distinct. A mechanical (17,27)
changed-forcing source has 128 integral run shifts and no strict
maximum decrease. The
[[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|globally least b=14303 control]]
has 20 rational strict profiles among 64 shifts, but only its empty
profile is integral. Neither source may replace the hypothetical
ordinary source in the implication being pursued.

The [[research/g0_cycles/trace_integrality/joint_run_shifts/supply_limits|bounded grammar, size and relation-lattice tests]]
do not establish a uniform no-selector theorem. Joint legal blocks
occupy proper residue subgroups, so sampling their charges as uniform
independent residues in a larger group would misstate even the finite
experiment. Full evidence is regenerated by the
[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|local replay]].


The [[research/g0_cycles/trace_integrality/joint_run_shifts/period_projection|wider run shifts and unnormalized projection]]
repair the fixed nearest-profile run-count failure: a signed full-D
filter lowers the primitive period-30 source to period six. The exact
smaller-algebra criterion retains period primes without dividing by the
period. A fixed-filter coprime transplant fails literal closure; a dense
period-31 refit succeeds only in the displayed E=1 instance, and the
least b=14303 control retains the prime 71. These tests leave ordinary
joint selection and arbitrary source coverage open.
