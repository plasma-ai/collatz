---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/argument_map
desc: |
  Full-target implications, held interfaces and missing suppliers for
  balanced phase exclusion. The signed count, inverse rates, priced
  stopping and basin repairs retain different open hypotheses. Scoped
  failed suppliers do not establish a cycle exclusion or a general
  obstruction to these methods.
tags: []
sources: []
created: 2026-10-21T23:28:30Z
updated: 2026-12-05T10:34:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/argument_map

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
every positive periodic point of the shortcut map `T` is 1 or 2.
The arguments assembled here do not prove it. They provide complete
conditional implications, exact identities, some quantitative estimates
short of the required rate, and counterexamples to specified suppliers.
The additional arguments are Plasma AI's author work at tier 0.
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] supplies
the necessary cycle equation and minimum facts at tier 1.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|main
sketch]] gives the definitions and derivations. This map identifies the
joins that remain unpaid and the conditions for reconsidering each
failed supplier. It is not a claim that the listed mechanisms exhaust
possible proofs.

## Full-target implications and their logical strength

Use chronological shortcut words, their literal carry `S(w)`, length
`A`, number of odd steps `K`, and full conductor `D=2^A-3^K`.
Put `N=binom(A,K)` and let `H` count all closing words, including
repetitions. The exact identity is `DH/N=1+R_(A,K)`, with the signed
Fourier sum and the `+1` offsets kept intact.

| Proposed supplier | Held implication and finite complement | What remains unproved |
| --- | --- | --- |
| An explicit eventual bound `1+R<=C(A+K)^d 2^(eta A)`, `eta<1/100`, on the specified even deep cells | The [repetition consumer](repetition_consumer.md) gives an explicit threshold and sends every possible nontrivial cycle to such a cell. No separate finite range remains. | The signed bound. With these quantifiers it is equivalent to L526: under L526 the count in the strip is zero. |
| A strict bound for the original coarse or compact positive phase | The [coarse consumer](coarse_cycle_consumer.md) and [compact consumer](compact_positive_phase.md) keep all decorated cycle words and give explicit contradictory repetition parameters. Their finite minimum input is checked through 200000. | The actual joint upper estimate. The critical bound of L906 exceeds the required exponent. No converse from L526 is asserted for these coarse bounds. |
| One common `u>0` and finite root constants with `T_u^m1(n)<=C(n) exp(-d(n)m)`, where `d(n)>u ln(1+1/(3n))` off the verified finite set | The [complete cylinder consumer](positive_phase_interfaces.md#the-complete-cylinder-law-and-a-root-dependent-consumer) contradicts the repeated inverse word at a least cycle value. Arbitrary finite `C(n)` introduce no extra finite range. | The positive-root rates. The common condition `d>u/600000` is stronger and sufficient; a converse implication is not established for either rate hypothesis. |
| One complete strict finite priced stopping certificate at each required root | L940 retains every branch and its boundary price; a preserved cyclic lower vector gives the contradiction. The finite exceptional set covers its complement. | Universal certificate existence, including the elapsed-time price. One complete certificate is not that universal construction. |
| Exact-price finite stopping, or a smaller member of every hypothetical nontrivial cycle basin | The [exact-price](positive_inverse_gain/exact_stopping_price.md) and [basin-minimum](basin_minimum_repair.md) arguments each give a full conditional consumer. | Each universal supplier is equivalent to L526. Proofs conditional on nonperiodicity, or identities for a proposed replacement word, cannot establish the missing hypothesis. |

For the first row,
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0) has the equivalence on the whole strip and for a wider range]]:
the bound `1+R<=C(A+K)^d 2^(eta A)` on every strip cell from a
starting length on, or on the even deep ones only, is equivalent to
L526 for every `C>=0` and every `0<=eta<=1-h_2(4/7)`, and so are a
bound by a fixed polynomial and the bound for the crossing slice.

The [simple-path occupation theorem](positive_inverse_gain/simple_path_occupation.md)
adds another exact qualitative equivalence: summable inverse chains at
all positive odd roots outside the checked finite set are equivalent
to L526. It proves summability at every nonperiodic root, so no
additional slow-nonperiodic divergence case remains. It supplies no
strict time rate. The [basin-kernel consumer](periodic_coalescence/basin_kernel.md)
also gives a full conditional exclusion if the actual basin of every
hypothetical nontrivial cycle has finite binary kernel, or satisfies
`f(3n+1)=f(3n+2)` at every nonnegative input. Restricted to that
hypothetical class, these universal suppliers are equivalent to L526
by vacuity in the reverse direction. A generic regularity assertion
including the trivial basin would instead imply full convergence.

The general width-based count argument has a different dependency:
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
`2^A/D<1024K^14` at tier 1 for its derivation from Rhin's published
Proposition, with the source-proof qualification on its card. That
argument still needs its explicit threshold and remaining cells if
used alone. The preferred repetition implication uses no L328 and
removes that separate remainder. L717's one-defect exclusion is context;
it is not a substitute for the unrestricted complement.

## Conditional convolution and signed phase

The balanced merge is an exact mixture of independent products before
closure conditioning. The [contribution interfaces](contribution_interfaces.md)
reconcile L889--L894's central, protected-prefix and folded estimates
with the located laws and L897--L900's tests. The source theorem is
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
Theorem 2.1]] at claims-checked, proof-unverified standing; no proof of
its structured-alternative contradiction is supplied.

The deciding failures and their surviving obligations are:

- **Top peeling and resolution.** The support `{1,2,4}` refutes the
  independent two-point top-peel convolution. Atom-scale norms are
  already fixed by injectivity. The balanced conditional product repairs
  the former error, but needs a genuinely coarse estimate. A binary
  merge's losses accumulate over both children, not just its depth.
- **Thin fibers and rounding.** L891's nonsingleton family has only
  polynomially many atoms in one factor and prevents the proposed
  uniform exponential gain. L889's central rotation cover preserves
  every closing orbit while avoiding that requirement. The width-16
  control in [supplier tests](conditional_flattening/supplier_tests.md)
  requires the rounding carry; separately rounded factors are not the
  true coarse convolution.
- **Lost addresses.** L890 and the controls at `(22,13)`, `(34,20)`
  and `(40,24)` show that independent quotient and remainder marginals
  invent a closing address, including at L892's protected-prefix scale.
  Translation preserves marginal norms and changes zero incidence.
  A replacement must control the compatible joint law.
- **Empty structured part.** L893's literal folded root is already
  norm-flat at the proposed source parameters. The specified cover
  stops there: its entire obligation is the located flat remainder.
  Better constants or incidence estimates on its empty structured
  forest do not pay that term. A different localized construction is
  not ruled out.
- **Local phase signs and order.** The [phase-arc tests](phase_arc_tests.md)
  have positive full-order resonances and a forbidden-midpoint
  configuration defeating every proposed scalar interval separator.
  The [first-disagreement test](first_difference_phase.md) has positive
  near-zero correlation even with opposite initial bits. Actual half
  maps reverse the order of 218 and 219 inside the stated admissible
  interval. None of these local signs or ordering claims can be used
  as the joint bound.
- **Located capacities and grid choice.** L897 refutes nonpositive
  normalized-overlap increments; the nonlinear capacities have a
  three-scale plateau at `(28,17)`. L898 defeats every common grid
  origin at its stated cell, and L899 defeats a fixed scalar correction
  between crossing laws. A persistent coarse return need not separate
  the addresses. Adaptive separation remains an unproved supplier.
- **Unit rotations and exchange.** The exact [unit filter](unit_rotation_balance.md)
  has an initial valuation charge exponential in the unknown closing
  mass; deleting zero moves that charge to the terminal error. Adjacent
  exchanges leave positive fixed and historical terms at `(24,14)`.
  [Longer exchange](longer_exchange.md) cancels its internal right-tail
  pairs but leaves ballot-fixed, winding and historical costs. The
  repeated trivial-cycle control refutes a uniform bounded-delay
  payment, outside the nontrivial density strip. A complete signed
  history budget in the required strip remains open.
- **Precision and adaptive choices.** L900's exponential original-law
  return moment defeats payment by return lengths alone. Exact mixed
  binary and ternary divisibility is not a mass bound. Common four-digit
  plans grow at `(40,23)` and local plans can grow at `(48,28)`;
  both controls are outside the stronger minimum fence. The
  [mixed-capacity construction](mixed_capacity.md) pays its initial
  and unresolved endpoint costs inside that fence, but still owes its
  complete block-covariance and propagated-error budget. The adaptive
  atom endpoint uses a different stopping rule and keeps frozen classes.
- **Norm-to-point conversion.** L894 proves a quantitative two-step
  contraction, while its monomial packet prevents a uniform constant
  gap. Fixed-length conditioning makes even the exact norm too large
  for the stated point bound. The
  [conditioned support test](conditional_flattening/conditioned_syracuse_test.md)
  separately rejects the direct fine-scale mixing import. These are
  failures of those conversions, not lower bounds on the signed count.

Reopening this chain requires a signed estimate for the actual paired
addresses, with a proved initial charge, every propagated error, and
the located terminal remainder. The outer rotation factor is used once.
Centered, divided and full-carry coordinates preserve exact closure but
do not silently preserve coarse cells. Repeated-word graphs stay in
the measure. Renaming the final count as a recurrence or trace supplies
no estimate.

## Coarse phase, inverse laws and time charges

The [positive phase interfaces](positive_phase_interfaces.md) distinguish
the original fixed-count law, its compact endpoint slices, the geometric
operator `P_p`, and the free-power operator `T_u`. L906 gives a critical
joint upper bound. L908 proves a fixed-endpoint transfer from a strict
geometric inverse bound, paying the original conditioning. L902 gives
a finite critical Green potential; L904's powers have strictly positive
local branching credit. None reaches the required global rate.

- **Broad windows.** In [coarse shadow windows](coarse_shadow_windows.md),
  the actual suffix `1^m` defeats a linear window budget inside the
  positive domain. A fourth-power budget still composes but is unproved.
  Arbitrarily high nearly neutral finite trajectories defeat its
  fixed-power height-potential supplier. L905 additionally gives a
  negative-cycle classification burden for the broad kernel, including
  escape from its oscillating zeros. That is a conditional burden, not
  a disproof of the broad estimate.
- **Real localization and scalar relaxation.** The [real restriction](localized_coarse_phase.md)
  preserves all cycle lower terms and removes the exhibited expanding
  shadows. The compact tent removes wider tails. L907 nevertheless
  refutes deleting literal suffix realizability: its unrealizable
  return defeats the desired strict estimate even with the exact
  prefix law. Ordinary linear prefix regularity does not repair that
  scalar envelope. Literal positive suffixes must remain coupled to
  the prefix.
- **Critical drift and powered drift.** L901 rejects its finite
  residue/pole potentials. L902's critical ratios approach their
  supremum. L903's complete finite-horizon entropy concentrates at
  varying roots; this does not refute a fixed-root estimate with an
  arbitrary finite constant. L904's transient at 3077 rejects its
  uniform powered drift for base exponents at least 3. L935's complete
  off-`F` transient at 425645 extends the specified failure to base
  exponents at least `5/2`. Other finite exception sets and the
  complete occupation estimate are not refuted by these witnesses.
- **Averages and terminal weights.** The ternary averaged norm loses
  its gain on extraction of a specified integer cylinder. L937's Haar
  concentration supplies no positive integer witness. L938's adaptive
  conditional mean has an extra terminal step and expands at 86093441.
  Partial Green mass ratios bound the complete ratio in neither
  direction. These facts require control of the actual complete rows,
  not extrapolation from a truncated inverse tree.
- **Occupation suppliers.** The [occupation attempts](positive_inverse_gain/occupation_attempts.md)
  retain a time charge on first descents. Actual long words defeat the
  stated scalar and power-weighted credits, and separated digit
  families defeat the full digit-sum potential after any fixed block.
  Distinct vertices force a large visited height, not an exponential
  relation between hitting time and the source and endpoint heights.
  First arrivals do not remove later cycle returns.
- **Minimum-floor excursions.** The [minimum-floor consumer](minimum_floor_excursions.md)
  permits a root-calibrated boundary rate. Two actual first-return
  paths have combined weight greater than one and defeat every
  proposed nondecreasing band potential, beyond every fixed floor.
  A general return-matrix spectral condition is exactly cycle
  exclusion on that band, and leaves the terminal excursion sum
  unpaid. A nonmonotone potential is not excluded by the test.
- **Proportional prefixes.** The [proportional-prefix construction](proportional_prefix_phase.md)
  pays literal strict first entrances. Its exact length tail cancels
  against the inverse target width, and its central window contains
  almost all balanced-prefix mass when a low predecessor exists.
  The actual endpoint-return term remains. Half-density padding does
  not turn that first-entrance result into the full marked estimate.
- **Finite stopping.** L940 pays all leaves in one strict certificate
  at 86093441. Un-killed logarithmic horizons and every fixed height
  multiple have their stated counterexamples. A growing-height
  source-tail proof still owes `c^j` at a depth-`j` leaf. The
  [source-reweighting tests](positive_inverse_gain/source_reweighting.md)
  reject unchanged-word sibling copying and the specified divergent
  exponential Green rows. Exact telescoping prices avoid this charge
  only by replacing the supplier with a condition equivalent to L526.
- **Integer addresses.** The [literal integer shadows](positive_inverse_gain/integer_address_tests.md)
  permit a cheaper mismatch, defeat greedy minimal repair and renew
  matching digits. Their varying roots do not refute fixed-root rates.
  The [Syracuse law](positive_inverse_gain/syracuse_measure.md) has biased
  conditioned digits; Haar or measure-typical estimates miss the
  specified integers. Final-excess splitting leaves small sources and
  arrival times unpaid. Exact interval recursion rejects the tested
  immediate contraction.
- **Analytic phase replacements.** The [phase-rigidity tests](positive_inverse_gain/phase_rigidity.md)
  reject the proposed full-space norm contraction and its interior
  analytic replacement. A rational cycle retains the resonant Mellin
  atom when integrality is discarded. Scalar word height already pays
  the available ternary precision for a nonreturn word; an actual
  return has zero residual. These failures leave the complete
  fixed-integer law unbounded at the required rate.

The [uniform simple-path estimate](positive_inverse_gain/simple_path_occupation.md)
is an additional held link. Every finite simple positive shortcut path
has at most `6X^(39/40)` values at most `X>=1`; deleting its last
`floor(log2 X)` vertices pays the endpoint needed for injectivity.
Its reciprocal tail above `R>=1` is at most `240R^(-1/40)`. Thus at
every nonperiodic odd root the exact affine product obeys
`P_m>=exp(-80)`, uniformly over every inverse word and depth. For
`u>0`, strict path weights and exact prices are comparable by the
fixed factors `exp(-80u)` and one. The quantitative remainder is
still the particular moment `sum_z z^(-u) exp(d tau_n(z))`.
Uncharged summability at `u>1` supplies no positive time exponent.

The [real/three-adic comparison](positive_inverse_gain/real_ternary_limit.md)
identifies the real Syracuse sum as `n(1-P)` and the three-adic sum
as `n`. Uniform simple-path occupation shows that coincidence from a
positive integer occurs precisely on a pure repeated integer cycle.
The qualitative nonperiodic issue is therefore settled; integer cycle
exclusion is still the target. A convergence-radius criterion fails
because its radius product is at most one. The specified certificates
`K ln(x)+c v_2(x-1)+phi(x mod 2^j3^k)` fail at the displayed three
transitions. The equation `D(w)|C(w)` identifies integer closure but
supplies no word-complexity estimate. None of these scoped failures
excludes an untested integer-specific mechanism. Transport to `3x+q`
rejects a proposed proof only when every premise and the adequate
quantitative bounds transport as well.

The [return calculation](positive_phase_interfaces.md#first-visits-time-charges-and-periodic-returns)
locates the common unresolved contribution. If a cycle through `n` has
odd period `K` and defect `delta=A ln2-K ln3`, its `j`-fold return
has weight `exp(-u j delta)`. A first-visit bound cannot delete it.
At a least cycle value, the sufficient rate is strictly above
`u delta/K`. The periodic contribution alone prevents that rate.
A proof must establish the bound at all required integer roots
without assuming in advance that they are nonperiodic.

L933's least-ancestor characterization does not establish its growth
premise. L934 and L939 retain the extra stopping-time consequences of
their all-root or polynomial-constant hypotheses; arbitrary finite root
constants do not carry the same consequence. L936's uniform branch
condition has a stronger convergence consequence than the cycle-only
consumer. These distinctions prohibit using a qualitative equivalence,
an averaged estimate, or a bound for a differently killed operator as
the missing time margin.

## Minimum decoding and bounded-climb renewal

The [minimum-pinning alternative](conditional_flattening/minimum_pinning/_index.md)
retains exact order-separation failures at `(65,41)`. L895 decodes
and rejects a nonzero in-pin return defect; the zero defect persists.
L896 identifies its strict minimum-residue assertion with its stated
all-integer stopping condition, without proving either. The first
coefficient dip does not force descent. Cofactor and separable-height
suppliers fail at the scoped witnesses. The
[arithmetic-height argument](conditional_flattening/minimum_pinning/arithmetic_height.md)
rules out its fixed finite-congruence/polynomial-valuation corrections;
the pair-distance relaxation has both signs on the tested noninvariant
sets. A cycle-specific inequality retaining the entire integer
complement remains open. A corner-only exclusion cannot fill it.

The distinct
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|bounded-climb
route]] has its own whole-target implication: a cycle has a finite
maximum climb, so a positive initialized rank forcing floor descent or
a larger climb would exclude it. Its post-mortems keep several different
failures separate.

- The actual climb-two reset `7163 -> 7651` rises above its original
  floor. Expanding-run families prevent a height-independent horizon
  and regenerate arbitrarily high valuation at a switch. L865 bounds
  repetitions of one word; it does not pay the next word.
- L866 and L868 defeat the stated finite-coordinate, monotone digit-run
  and height ranks. Frozen and moving quotient coordinates fail on the
  retained actual chains. Fixed-radix transfers and increasing-base
  restart payments do not meet their required hypotheses.
- L867 supplies local selected-word nonvanishing and an exit after at
  most two complete copies, using qualified L328 and an explicit finite
  input. A longer cycle need not be that selected word; a global switch
  budget still has to retain the original floor.
- L869's rational-base rank terminates fractional paths and identifies
  integer word cycles with actual positive cycles. Integer suffixes
  can be born, complete digit-count vectors can persist, padded
  precision can rise, and leading deletion has both signs. The
  fractional rank does not control the remaining integer paths.
- The canonical-entry deadline pays the initial ordinal credit, not
  its later lifetime. An arbitrary depleted-state counterexample is
  not a reachable positive counterexample. A fully initialized
  `3n-1` control does exhaust, so the same sign-independent scalar
  bounds do not prove positive non-exhaustion.
- [Paid carry ancestry](../bounded_climb_exit_rank/carry_ancestry.md)
  permits charging at absorption packets and enlarges the earlier
  available budget. Absorption can still end above the original floor;
  the normalized companion needs its terminal carry, and the cyclic
  carry sum telescopes without a deficit.

The remaining input is positive non-exhaustion for the actual initialized
packets, with their full history. It is neither a consequence of local
exit nor a supplied strict inverse rate. A retry needs a payment across
changing words and integer births; another static valuation is not that
payment.

## Periodic repair and the least basin member

The [periodic-repair account](periodic_repair_boundary.md) tries to
construct a strictly smaller positive periodic coalescer. That would
contradict equality of their eventual cycles. The universal construction
is equivalent to L526, since L526 also makes its nontrivial input class
empty. Its accepting constructor is not held.

- A fixed collision word changes its ternary fiber when the endpoint
  moves: an integer displacement must be divisible by `3^L`.
  Unit-displaced endpoints reject every odd-containing word in the
  specified fixed catalog.
- Padding the catalog by input periods makes its real maps contractive
  but removes all nontrivial admissible integer boundaries in the
  trapping interval. Real contraction does not repair arithmetic
  acceptance.
- Phase copying doubles forever in the trivial-cycle control. The
  closest-predecessor rule fails the rational height/trap test, and
  actual local integer repairs can have only a doubling past. These
  controls do not exhibit a nontrivial positive integer cycle; they
  refute the claimed inference from local data to a bounded whole past.
- Same-phase surgery in arbitrarily many period copies has a separate
  full-conductor divisibility obstruction. A rational minimum can
  decrease, but the displayed integer completion still fails. Different
  edit phases require a new divisibility and minimum argument.
- L973 gives exact acceptance and a conditional whole-block height
  bound for changed-endpoint separator transfers. The unit-displacement
  and copied-prefix tests restrict its operation; a rational renewal
  failure has only its stated scope. Total accepted integer renewal,
  including the short-run and missing-block complement, remains open.

The [least-basin variant](basin_minimum_repair.md) instead takes
`m=min B(C)`, where `B(C)` consists of all positive integers eventually
entering a hypothetical nontrivial cycle `C`. It needs only a finite
replacement with origin below `m`. If a word `v` has clocks `B,L`
and ends at a known basin point `z`, its exact obligation is

\[
 a=\frac{2^Bz-S(v)}{3^L}\in\mathbb Z,
 \qquad 0<a<m.
\]

Integral positive endpoints enforce literal parity and positivity.
The transient prefix from the original basin minimum and the strict
comparison with that minimum still have to be paid. L973's local
decrease at a larger cycle phase does not imply this whole-word result.

The failed suppliers retain the following reopening conditions:

- The `23/5` rational-lattice basin has no smaller positive member.
  Positivity, recurrence and a discrete lattice alone are insufficient;
  a replacement must use an additional justified integer restriction.
- Fixed-loop pumping spends one ternary discrepancy: with fixed head
  and tail, nonzero discrepancy bounds the number of repeats, and zero
  discrepancy makes the loop removable. Changing the word is a different
  problem, not an unlimited reserve from the same loop.
- Independent clocks solve a new congruence but can require a
  representative too large for the height comparison. The explicit
  convergent family has least exponent `3^(s-1)` and no decreasing
  origin in that construction. A useful representative must be short
  at the actual phase, not merely exist.
- The ternary return coordinate has an exact same-basin companion,
  but its small bridge is not forced. The quotient and shifted quotient
  transplants fail at literal branch changes, and a constant valuation
  correction has an unbounded reset. A compensated multi-step bridge
  remains unconstructed.
- The homogeneous completion of a periodic word is zero. A positive
  finite-horizon completion needs an exponentially growing initial
  reserve and can have uniformly bounded reciprocal cost over many
  original periods. Bounded original height does not bound that
  companion. A different completion would need a new construction.

The universal finite basin repair still has no proved slack: it is
equivalent to L526. No strict inverse rate, signed count bound or
positive packet-renewal theorem follows from these local identities.
Each route remains open at its stated interface. Their conjunction
without one of the missing suppliers excludes no additional cycle cell.

## Semantic basin kernels

For an actual positive cycle `C`, let `f(0)=0` and let `f(n)`
indicate its full basin at positive integers. Then
`f(2n)=f(n)` and `f(2n+1)=f(3n+2)` on all nonnegative arguments.
These equations and labels on the finite cycle do not themselves
identify a finite family of basin functions.

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974's author-tier-0 transfer]]
proves `K_2(f)={f} union U_3(f)`, where `U_3(f)` consists of
`n -> f(3^k n+r)` with `k>=1`, `0<r<3^k`, and `3` not dividing
`r`. Every such restriction has a literal positive inverse word with
`k<=A<=4k`, and this family is closed under both binary and ternary
digit restrictions. The binary kernel of any one unit state contains
exactly the unit states at its level and higher. Its finiteness is
therefore equivalent to finiteness of the original binary kernel;
restricting to one cycle phase does not weaken the missing input.

If that kernel were finite, `g(n)=f(3n+2)` would have finite kernels
in both bases. The [source-qualified Cobham application](periodic_coalescence/basin_kernel.md#two-base-rigidity-consumer)
then makes `g` ultimately periodic, with its zero and digit-reading
conventions reconciled. The held source remains claims checked,
proofs unverified. The elementary
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975 rigidity argument]]
uses `g(4n)=g(3n)` and `g(4n+2)=g(n)` to force positive constancy
of `f`. It also proves the same conclusion directly from the single
all-input identity `f(3n+1)=f(3n+2)`, without Cobham. For a nonempty
actual basin the constant is one, so its cycle must be `{1,2}` and
all positive integers enter it. Neither claim asserts kernel finiteness
or constructs the all-input identity.

The [failed constructors](periodic_coalescence/basin_kernel.md) retain
separate scopes. A finite cycle returns the constant term of a lifted
state but leaves its multiplier growing. The rational `23/5` basin
refutes the proposed phase quotient under its shared hypotheses;
its offset-five numerator dynamics do not refute an integer-specific
supplier. Entire parity transduction has infinitely many residual
states, which does not prove that membership requires infinitely many
states. Finite backward saturation has growing kernels, but that does
not prove the limiting kernel infinite. Every cycle basin meets every
binary cylinder, so a fixed low-digit quotient loses membership; a
finite automaton reading the whole input is a different object.

A positive integer family gives a sharper failure of bounded literal
collision certificates. For every `H>=0`, the starts
`3*2^(H+2)-5` and `3*2^(H+2)-4` cannot meet with either clock at
most `H`. Their signed shadows differ by at most nine while their
positive corrections differ in `12Z`. This leaves later coalescence
open. The attempted unbounded pair recursion has a six-step family
whose coefficient ratio grows by nine, so its finite exact-state and
endpoint-height rank proposals do not terminate as required. A retry
needs a whole-domain semantic identity or a different proved rank.

No such supplier is supplied by uniform reciprocal occupation, and
kernel normalization supplies no exponential hitting-time estimate.
The composition therefore retains two distinct missing inputs, beside
the original signed phase and minimum-complement obligations. The
short-run, missing-block and total separator-renewal complements also
remain. All additional project results are author tier 0; none removes
a nontrivial positive cycle cell.
