---
name: research/g0_cycles/phase_sensitive_cycle_counting
desc: "An editable cycle argument with exact displacement transport, signed auxiliary constructions, counterexamples to proposed bounds, and an unresolved zero-class estimate."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# research/g0_cycles/phase_sensitive_cycle_counting

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/phase_sensitive_cycle_counting/auxiliary_relations|auxiliary_relations]]: Explicit signed coefficient rules pass finite tests but become homogeneous identities or exceed their height budget at zero return.

[[research/g0_cycles/phase_sensitive_cycle_counting/branching|branching]]: Common-displacement branching is exact transport of bounded return displacements; it recovers the retained finite exclusions and control cycles but supplies no zero-coefficient estimate.

[[research/g0_cycles/phase_sensitive_cycle_counting/calibration|calibration]]: One- and two-block calibration preserves the qualified Rhin input and distinguishes cycle exclusion from a stronger class-collision estimate.

[[research/g0_cycles/phase_sensitive_cycle_counting/evidence/_index|evidence/]]: Exact sectioned evidence for phase transfers, canonical windows, decorated forcing, controls, calibration and literal counterexamples.

[[research/g0_cycles/phase_sensitive_cycle_counting/failures_and_next_tests|failures_and_next_tests]]: Exact failure points of the phase and height suppliers, their remaining scopes, and mechanisms with concrete first tests.

[[research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus|fixed_modulus]]: An explicit rounding rule completes the fixed-modulus certificate criterion under its source qualification; nonseparation, positivity, and residue repairs still lack uniform strictness.

[[research/g0_cycles/phase_sensitive_cycle_counting/forcing_and_carries|forcing_and_carries]]: Literal unit forcing, a general decorated denominator family, and the height restriction that separates that family without yet proving cycle exclusion.

[[research/g0_cycles/phase_sensitive_cycle_counting/integer_windows|integer_windows]]: Canonical windows become actual integer cylinders; a compact displacement band gives an exact signed transfer whose strict zero bound remains open.

[[research/g0_cycles/phase_sensitive_cycle_counting/phase_pairs|phase_pairs]]: Pair-specific phase separation repairs an overly large global height bound on the seven retained words, with exact exceptions to a pair-only supplier.

[[research/g0_cycles/phase_sensitive_cycle_counting/phase_transfer|phase_transfer]]: Balanced and mixed cyclic cuts give finite signed phase certificates; explicit collisions delimit the injectivity and drift suppliers.

[[research/g0_cycles/phase_sensitive_cycle_counting/run_factors|run_factors]]: Separate odd-run minima do not combine; exact canonical residues of proper factors detect structure lost by the density bound.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526:
every positive periodic point of the shortcut map is 1 or 2]]. The map is
\(T(x)=x/2\) for even \(x\) and \(T(x)=(3x+1)/2\) for odd \(x\).
The target remains open. This argument retains signed phases and actual
integer paths; its uniform exclusion step is still missing.

## Notation and exact integrality

For a binary word \(w\) of length \(N\), weight \(K\), and odd positions
\(p_0<\cdots<p_{K-1}\), write

\[
M=2^N,\quad Y=3^K,\quad D=M-Y,\qquad
\rho(w)=\sum_{j=0}^{K-1}3^{K-1-j}2^{p_j}.
\]

The periodic rational point is \(x(w)=\rho(w)/D\). For \(D>0\) and
\(K\ge1\), it is positive and has exactly the prescribed shortcut
parities. Its reduced odd denominator is \(q(w)=D/\gcd(D,\rho(w))\).
The rotation identity is

\[
2\rho(\sigma w)=3^{w_0}\rho(w)+w_0D.                 \tag{R}
\]

Thus the full condition \(D\mid\rho(w)\), and also \(q(w)\), is invariant
under rotation. An integer orbit is used here, not merely a rational
closure or a set of locally consistent residues. Each primitive integer
\(N\)-cycle contributes \(N\) distinct indexed words to the zero fiber.

Any positive integer cycle satisfies
\(2^N=\prod_{x_i\ {\rm odd}}(3+1/x_i)\le4^K\).
Equality forces the orbit through 1. Therefore a nontrivial cycle has
\(N\ge3\), \(D>0\), and \(N<2K\). These are the cells to exclude uniformly.

## Whole-target argument

1. **Proved.** Encode the numerator with the exact phase recurrence
   \(P_{n+1,k}(X)=P_{n,k}(X)+X^{2^n}P_{n,k-1}(X^3)\).
   Cyclic cuts preserve the zero fiber. The [split construction](phase_transfer.md)
   excludes the complete primitive \((16,10)\) family, including its
   three-block family, and the complete \((27,17)\) family. These are
   finite certificates, not a uniform inequality.
2. **Proved.** Put
   \(B=\lfloor2^{N-K}(3^K-2^K)/D\rfloor+1\). Every hypothetical integer
   cycle is contained in \(I=\{1,\ldots,B-1\}\).
   [[theory/g0_cycles/L1148_compact_return_window/_index|The compact return
   lemma]] bounds a length-\(N\), weight-\(K\) return displacement by
   \(R=\lfloor(3/2)^K\rfloor-1\). It also excludes a specified general
   family of small-denominator rational phases from this height window.
3. **Proved identity.** On actual integer paths staying in \(I\), form
   \(Q_{N,K}(X)=\sum_a X^{T^N(a)-a}\). The [integer-state transfer](integer_windows.md)
   retains the entire path and its phases. With \(2^J>R\), the signed
   \(2^J\)-character average extracts exactly \([X^0]Q_{N,K}\).
   [[theory/g0_cycles/L1111_displacement_transport/_index|Exact displacement
   transport]] identifies this coefficient with the number of starts whose
   first J transport steps all remain in S. Its common-displacement
   branching rule and component decomposition are exact, but leave class
   zero invariant.
4. **[GAP 1: open.]** Prove
   \[
   [X^0]Q_{N,K}<N
   \]
   uniformly over the nontrivial cells above, using the coupling of the
   actual paths. No suitable signed coefficient, discrepancy, or maximum
   multiplicity estimate is supplied.
5. **Proved conditional implication.** A primitive integer \(N\)-cycle
   contributes \(N\) starts to this coefficient. Step 4 would exclude it
   and prove L526.

The hardest open link in this formulation is equivalent to the target:
if L526 holds, every coefficient in step 4 is zero; conversely steps 2,
3 and 5 reduce every nontrivial cycle to such a coefficient. No claim
of a strictly weaker keystone, or independent confirmation of that
classification, is made.

## What the tests decide

The phase transfer succeeds on the required three-block test even where
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|L1132's
aggregate magnitude and collision certificates fail]]. Retaining dependence
also reproduces the complete adjacent-residue correlations at \((27,17)\).
This establishes that those earlier failures do not themselves preclude
phase-sensitive transfer. It does not supply the missing uniform bound.

The alternative carry description is exact:
[[theory/g0_cycles/L1142_shortcut_carry_automaton/_index|carry extinction
is bounded integer closure]]. The
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|decorated forcing
family]] proves that a linear extinction-height bound cannot be extended
to arbitrary positive forcing. The compact return window supplies a
concrete literal-unit restriction that this family lacks. Nevertheless,
large-denominator nonclosing integer paths survive that restriction.

Two proposed counting repairs are false. A dyadic estimate with prefactor
two fails on the endpoint family at \((21,13)\). More substantially,
[[theory/g0_cycles/L1149_bounded_path_collision_bound/_index|1198 retained
bounded paths at \((46,29)]] already produce \(N(N-1)\) ordered
nonzero-displacement collisions. All have full reduced denominator \(D\).
This refutes the proposed uniform total-collision estimate after the
height repair, while leaving maximum multiplicity and signed zero-fiber
control open. [The failure log](failures_and_next_tests.md) states the exact
scopes and possible replacements.

## Calibration, controls, and standing

[One- and two-block calibration](calibration.md) recovers the known
small-block exclusions with its published-source qualification. It does
not prove the composition-partitioned collision estimate outside the
finite remainder. The [forcing and carry analysis](forcing_and_carries.md)
retains the positive \(3x-1\) cycles through 5 and 17, the positive
\(5x+1\) cycles through 13 and 17, and negative \(3x+1\) cycles.

L1142–L1148 have author-recorded proofs and L1149 an author-recorded
refutation, all tier 0. The universal statements rest on their displayed
proofs. [Executable evidence](evidence/_index.md) recomputes the finite
certificates, controls, and counterexamples. No independent review or
Lean warrant is claimed. The closure interfaces
[[theory/g0_cycles/L1140_nonnegative_carry_closure/_index|L1140]] and
[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|L1141]]
remain closure criteria; they do not supply exclusion.

The [common-displacement branching rule](branching.md) is explicit.
The full (46,29) window has 28037 starts, maximum multiplicity seven
and 12600 ordered collisions. Six remains the correct maximum of the
retained L1149 subset. The rule reproduces the (16,10) and (27,17)
exclusions, but reads as an identity on class zero.

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/_index|The
product-of-marginals and prefactor-two suppliers fail even after every
intermediate height constraint is imposed]]. Exact finite-component
accounting supplies no charge for cycle vertices. A uniform bound on
the maximum of all displacement coefficients would be sufficient, but
its converse from L526 is not established.

The [signed auxiliary repair](auxiliary_relations.md) constructs finite
certificates and a symbolic rule on the seven-start group. Its small
relation becomes homogeneous at zero return; a nonzero congruence wrap
then reaches or exceeds the height budget.
[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|Allowing an
arbitrarily large dyadic modulus makes the word-height criterion
equivalent to nonintegrality of the individual word]].
[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_index|The
global-height version has a primitive rational counterfamily]]. These
are author-recorded results at tier 0, with exact rerunnable evidence;
none supplies the uniform zero coefficient bound.

The remaining input is a nonzero short modular auxiliary, or a charge
leaving a cycle's own orbit, derived from positive literal 3x+1 word
structure. It is unknown.
[[theory/g0_cycles/L1115_adjacent_swap_isolation/_index|An interval
isolation theorem blocks the tested adjacent-swap charge]].
[[theory/g0_cycles/L1116_repeated_prefix_overflow/_index|A repeated-prefix
rule constructs an overflowing proper factor]] uniformly for the
structured three-block family in [the factor argument](run_factors.md).
[[theory/g0_cycles/L1117_phase_pair_separation/_index|Pair-specific
phase differences]] repair the global-height failure on the seven
(46,29) words, but two small words falsify an unrestricted pair-only
supplier. These results are all author-recorded at tier 0.

## Fixed-modulus auxiliary formulation

The [combined sketch](phase_pairs.md) has the following exact standing.

1. **Proved.** A hypothetical nontrivial cycle gives a primitive
   positive word in the cells above, with full \(D\mid\rho\).
2. **Proved.** A separating phase pair excludes its word, by L1117.
   All remaining words satisfy the simultaneous nonseparation
   inequalities.
3. **Proved, with the stated source qualification.**
   [[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|An
   explicit rounding rule]] constructs a nonzero modular auxiliary
   at \(2^{N+J}\). Its size obeys
   \(\|c\|_1X/M\le1/q+\Sigma X/(2M)\). A strict auxiliary exists
   exactly when q>1 on the stated cells; the uniform tail uses
   qualified L328. This does not prove q>1.
4. **[GAP 2: open.]** Obtain strictness from the positive literal
   cyclic equations and simultaneous nonseparation, without assuming
   q>1. Alternatively prove the signed zero-class estimate directly.
5. **Proved conditional implication.** Such strictness contradicts
   an integral orbit by the nonzero integer dot-product lower bound,
   so steps 2 and 4 would exclude every nontrivial cycle.

The [fixed-modulus analysis](fixed_modulus.md) gives the explicit rule,
the symbolic decorated-family comparison, and the positive-coefficient,
residue, denominator, and run-count repair tests.
[[theory/g0_cycles/L1119_nonseparation_run_obstruction/_index|The
nonseparated class contains a primitive eight-run word]], so it cannot
be reduced to the calibrated one/two-block cases. The positive repair
lacks a fixed-modulus size bound; the residue image has the same zero
set as the canonical carries and lacks an extinction estimate.
These are precise open links, not impossibility results. The
[failure and test page](failures_and_next_tests.md) states the scopes.
The one/two-block calibration and its source qualifications remain
in force. L526 remains open.
