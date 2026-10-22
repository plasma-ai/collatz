---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/shmerkin_flattening_ceiling
desc: |
  Open lead through balanced conditional convolution: the literal
  top-peel convolution is refuted by {1,2,4}, and the specified folded
  source cover stops at its norm-flat root. The conditional product is
  exact; a useful joint estimate retaining the closing phase remains open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T20:44:00Z
updated: 2026-10-22T02:27:14Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/shmerkin_flattening_ceiling

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: the joint closing estimate is open.** The literal top-peel
convolution premise is false. The conditional product is exact, but the
specified folded source cover is already norm-flat at its root. All
retained elementary arguments are at author standing; no cycle exclusion
has been proved here.

## The operation and the replacement

For a fixed-length, fixed-weight shortcut parity word, let `S(w)` be its
integer affine carry and `mu_(A,K)` the uniform carry law. Top peeling
is a binomially weighted mixture of two different child laws. It is not
in general convolution with an independent two-point law. The cell
`(A,K)=(3,1)` has support `{1,2,4}`. A positive convolution with two
nonsingleton factors and only three support points must have an arithmetic
progression as support, which this set is not.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase-exclusion route]] proves the actual conditional convolution:
for `A=a+b` and `j` ones in the first block,

\[
 \mu_{A,K}=\sum_j
 \frac{\binom aj\binom b{K-j}}{\binom AK}
 \left(D_{3^{K-j}}\mu_{a,j}*D_{2^a}\mu_{b,K-j}\right).
\]

It includes singleton-factor fibers. Conditional independence holds
before closure or a minimum-of-cycle condition; imposing either may
couple the blocks. The route's exact finite evidence checks the identity,
its sign controls and its closing-residue consumer.

## The claim shape

Seek an explicit coarse-scale `L^q` window-multiplicity bound for these
conditional convolutions. Name the window width, the normalization and
all constants. Carry support can exceed `2^A`; a dyadic unit-interval
normalization must exceed the actual maximum
`2^(A-K)*(3^K-2^K)`. At unit integer scale the norm is already fixed
by injectivity and the binomial census, so that identity supplies no gain.

[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
(2019), Theorem 2.1, printed page 20]], supplies a finite dyadic inverse
theorem: failure of convolution decay implies structured regular subsets.
A bespoke decay argument must exclude that structured alternative where
the nonflattening antecedent holds. Perfect
integer separation and exact counts do not do so by themselves. The
source's proof has not been verified here.

If Theorem 5.1 is used, its pleasant model (Definition 1.9), and the
differentiability and strict inequality for the spectrum function in
Proposition 4.6, remain separate hypotheses. Direct use of Theorem 2.1
avoids importing Theorem 5.1's setting but supplies no free decay estimate.
The source states existence of its small constants without the numerical
bounds needed by this cycle consumer.

## Role and loss tests

The ceiling is only one input. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
route's signed zero-phase sum]] is the actual arithmetic consumer.
Translations preserve marginal `L^q` profiles and change intersection
with the closing residue. A phase-blind ceiling cannot by itself exclude
that residue. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/carry_spectrum_order_gaps/_index|carry-spectrum
order-gap route]] records the related displacement obligation.

The three tests for this successor are:

- **Accumulated loss.** A constant loss at every node of a binary merge
  tree can be linear in `A`, even though its depth is logarithmic. Derive
  the actual recurrence; do not count depth in place of internal nodes.
  The cycle consumer needs a total loss below its explicit entropy margin.
- **Missing phase.** A bound invariant under translating the carry support
  cannot select the actual closing residue. State the additional phase
  statistic and the inequality that keeps it through the analytic step.
- **Structured fibers.** Where its nonflattening antecedent holds, show why
  the source inverse theorem's branching alternative is impossible, and handle
  the singleton fibers and their exact mixture weights. A larger finite
  census alone does not prove a uniform contradiction.

These tests concern the specified method. Failure of a proposed estimate
is not a theorem that every flattening method fails.

## Source ingredients and fences

The [[../library/openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|entropy-rate
source card]] records an explicit entropy ingredient, Lemma 3.2, for a
finite law and independent copies. It could be investigated on a genuine
conditional factor of the balanced merge. The false top-peel operation
cannot justify applying it. An entropy-to-`L^q` bridge, its nonsaturation
input and effective scale bounds are still owed; none is imported here.
The card distinguishes its formally checked statements from the remaining
unverified proof claims.

The literal `+1` determines the carry offsets and the phase. The actual
negative cycle through `-17` at `(A,K)=(11,7)`, `Delta=-139`, remains
a sign control; positive-conductor estimates must not erase that fence.
Real-line source theorems have no automatic 2-adic or 3-adic reading.

## Post-mortem and next test

Top peeling failed because the child distribution depends on the peeled
bit. The replacement is a conditional product law at a balanced cut,
which is proved rather than assumed. The first analytic test is the
`(A,K)=(6,3)` split with weights `(1,9,9,1)/20`, including the
singleton fibers and the trivial-cycle carries `37,74`. The sustained
problem is a useful coarser-scale estimate with controlled losses and an
actual-phase companion, not another proof of atom-scale injectivity.

The balanced route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]] needs the total count only on large even cells with
`Delta>=2^(A-1)`. Its explicit implication covers every original cell
by repetition, without a separate finite remainder or a width theorem.
The required signed bound remains open and must include repeated words.

For that consumer's crossing product, the balanced route proves a direct
root norm bound with the actual residues folded modulo `D` before dyadic
padding. At width `w<=A`, every nonempty left restriction with the right
factor full has relative `L^q` norm at most
`[6w(A/2+1)2^(-3A/40)]^(1/qprime)`, in the specified large deep
cells. Theorem 2.1's statement forces `epsilon<=delta/qprime`; a point
mass convolved with a sufficiently large uniform support gives the
test. Consequently the proposed small-loss cover stops at its full root.
No structured packet remains for a one-child branching estimate to pay.
The complete proof and thresholds are on the balanced route. Extracting
numerical source constants or improving that empty branch cannot repair
this particular supplier. A different located construction remains open.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/centered_pairs|ordered
pair law]] exposes the center and a signed recurrence. Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests|two
local phase tests]] give exact limits on possible companions: full-order
positive resonances prevent a uniform favorable sign per profile, and
forbidden midpoint orientations prevent universal separation by one
scalar interval, even when the profile avoids zero. These are failures
of those suppliers, not of Shmerkin's inverse theorem. A useful analytic
application must name the signed aggregate or discrete geometry that it
actually controls, and account for the profiles to which it does not apply.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|central
crossing reduction]] gives a more specific input: one near-balanced
slice with opposite first bits covers every word of the required strip
up to a factor `A`. Its two tail laws have uniformly positive entropy,
and its additive offset is explicit. This removes thin root fibers
without discarding their probability. It proves no contradiction to
Theorem 2.1's structured alternative and no signed decay. Repeated words
remain as an explicit graph inside the product law.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/first_difference_phase|two-conductor
test]] refutes a proposed composition rule: even with opposite first
bits, the actual difference congruence can increase the probability of
a near-zero sum band. Marginal flattening therefore cannot be turned
into a joint zero estimate by assuming negative dependence. A proved
joint inequality and its accumulated losses are still required.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/contribution_interfaces|composed
coarse and located interfaces]] retain the proved central,
protected-prefix and conductor-folded gains, the exact remainder
dependence, and the full pair-cover recurrence at author standing. The two source grids keep their
translations and the integer reflection offset. At terminal width `w`,
incidence costs `4w` once; the located norm-flat charge has no mesh
divisor. The aggregate arithmetic estimate and that charge remain open.
Centered and literal carry coordinates preserve exact closure but do not
silently preserve coarse profiles. This composition specifies the missing
input; it supplies no signed estimate and no cycle exclusion.

The folded estimate permits every left restriction while retaining the
full right factor. It supplies no paired conditional correlation after
both margins are restricted. The exact length-dependent renewal operator
also retains the phase, but its norm-to-point estimate incurs an
exponential loss after length conditioning. Adaptive binary and ternary
precision gives an exact local variation credit; automatic contraction
still fails on its stated positive cells. The composed interface keeps
these domains distinct and leaves the full signed loss budget open.

A further
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|coarse
ternary-kernel consumer]] has an exact finite minimum input and an
explicit decorated-word repetition argument covering every original
cycle. Its upper bound is open and is not supplied by the source theorem.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|weighted
suffix-window attempt]] retains the joint real and ternary phase. A
linear window budget fails even after its singleton suffix has been
charged its original probability. Higher window powers still compose
with the kernel, but a local potential comparable to a fixed power of
integer height cannot supply the needed contraction. The remaining
obligation is a quantitative joint estimate, including all interval
translates and exceptional mass.

The broad kernel has a further
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-cycle
obligation]], even on positive conductor cells. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]] keeps only `0<x(w)<=A` with the original weights.
This preserves the complete positive-cycle consumer and excludes the
exhibited expanding negative suffixes. Its strict quantitative bound
remains open; no source theorem supplies it automatically.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
tent refinement]] keeps that full conditional consumer and removes wider
real windows. It has an unconditional joint upper bound at the critical
positive-inverse exponent, filed as
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|L906]],
but still lacks the strict gain. Its scalar odd-lattice relaxation fails
even with the exact prefix law, cut coefficient and real restriction:
[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|L907]]
constructs an unrealizable return from one to one that defeats every
subcritical bound. The next analytic contribution must retain actual
suffix realizability; ordinary linear prefix regularity followed by
that lattice envelope is insufficient.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_phase_interfaces|positive
inverse interface]] has a constructed critical Green bound and a
convergent nonlinear branching gain at author standing. A finite-exception
lemma absorbs verified transients, but its strict largest-branch estimate
outside that set is refuted for base exponents at least `5/2` by
[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|a complete
positive integer certificate]]. Smaller base exponents and the full
occupation estimate remain open. The geometric path weights are not the
original conditioned word law. A strict fixed-root improvement has its
own full-cycle consumer.
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908]]
also transfers a strict geometric inverse estimate at the density fence
to the compact fixed-endpoint slices, paying their original conditioning
with a polynomial factor. Finite endpoint constants suffice for the
cycle contradiction. The strict inverse premise remains open; the
nonlinear criterion is not automatically that geometric estimate, and
wider Fejer tails remain unpaid. Minimum decoding retains
its integer complement, and height-selected word exits retain their
global switch budget. None provides the missing phase estimate through
the source inverse theorem.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions|minimum-floor
slice]] retains all decorated cycle words and supplies a further
root-calibrated conditional consumer. Its attempted nondecreasing
boundary potential is refuted by two literal return paths, while a
general boundary spectral condition retains the original cycle
question exactly. The full excursion rate, including its terminal
term, remains open. The source inverse theorem supplies no estimate
for these particular integer addresses or their return times.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|half-density
proportional-prefix test]] gives a further concrete scale test. Exact
fixed-count fractional moments stay bounded, while the actual central
target width grows with the total length. Every central balanced fiber
therefore places almost all mass in that window when a low literal
predecessor exists. Microscopic entropy does not contradict the inverse
theorem's structured alternative at this scale. Literal first entrances
do admit an exponential bound, but possible returns retain the missing
arithmetic obligation. No proof of the source theorem or of a whole
cycle exclusion is inferred from this calculation.

The composed [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_phase_interfaces|positive
interfaces]] also separate two further arithmetic requirements.
L939's polynomially controlled all-time inverse rate entails a
logarithmic stopping bound on the basin of one, with its exact
root and parameter qualifications. L940's finite stopping criterion
instead has a full cycle consumer and one complete integer certificate,
while existence at every required integer remains open. Shmerkin's
structured alternative supplies neither that universal certificate
construction nor a bound on its priced boundary times. At the exact
telescoping price, the all-integer stopping assertion is equivalent
to L526. Exact costs lie below priced costs; the reverse certificate
implication remains unproved. Literal integer-address tests show that
matching digits can regenerate after cheaper mismatches, and reject
the specified greedy and nonrenewable-credit repairs. Their varying
roots do not refute a complete fixed-root occupation estimate.
Paid prefix absorption likewise leaves positive integer renewal open. None of
these interfaces turns a marginal norm estimate into the missing
closing-phase control.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary|periodic-repair
alternative]] makes the arithmetic boundary explicit in a different
construction. Finite coalescence does not preserve periodicity; a
contractive real catalog can have no admissible integer origin in its
trapping interval. Its unit-displacement and repeated-surgery restrictions
retain the literal offsets and both integer address conditions. They
reject those completion rules, not Shmerkin's theorem or every repair
method. No inverse-theorem conclusion supplies the remaining off-address
integer construction automatically.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/basin_minimum_repair|least-basin
variant]] removes the requirement that a smaller coalescer itself be
periodic. Its universal finite repair is still equivalent to L526.
Fixed-word pumping keeps one ternary discrepancy, and fresh congruence
representatives can exceed the admissible height. A ternary return map
has an exact basin companion but no forced decreasing bridge; a positive
rounded completion pays a growing initial reserve across repeated
periods. None of these arithmetic constructions supplies the source
theorem's missing phase input, and none refutes the source theorem.
