---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density
desc: |
  Under the stated hypotheses the natural density of visits to one
  exceeds 2^(-25908). With the corresponding visit pack at least
  floor(N/2^26102) odd starts in (N/3,N) meet both logarithmic
  deadlines for every positive N.
tags: []
sources: []
id: L14009
statement: |
  Let rho be the natural density of positive integers visiting one.
  Let A(N) count odd integers v in (N/3,N) visiting one within both
  floor(10.42818 ln v) ordinary steps and floor(3.47606 ln v) Syracuse
  steps. For (p,q)=(25908,26102) take one family of accepted unit
  classes at 2230, 2260, 2280, 2300, 2340 and 2400 trits, and F
  the union of their extensions to 2400 trits. Assume the starting
  deficits and transfer hypotheses of continuation.md and the
  binary likelihood bounds of comparison.md. Use the visit pack
  of terminal.md (2D-B <= 13119 for N >= 2^135002 t) for timing.
  For the other pairs use the score, support and expansion hypotheses of
  receivers.md. For (p,q)=(42608,42802) use both tests of
  eighteen.md at threshold 4.352 with the indicated moments and
  cutoffs. Take F to be the union of all 2400-trit extensions
  passing either test at any of the six precisions. For
  (48938,49132) or (97425,97619) use only the original six sets
  at 4.755. For q=42802 or 49132 use the visit pack of deadline.md
  (2D-B <= 26119), and for 97619 the earlier timed hypothesis
  of inputs.md. With the shifted fine cells, translated cube and
  capacity bounds of inputs.md, use (164039,164233) on the selected
  family, or (140795,140989) on the full score set with the extra
  score, support and local lift hypotheses of nested.md. In each
  case on the same set F modulo 3^2400, the central mass and shape
  hypotheses imply rho > 2^(-p) and the corresponding timed hypothesis
  implies A(N) >= floor(N/2^q) for every positive integer N. An
  ordinary step halves even v and sends odd v to 3v+1. A Syracuse
  step sends odd v to the odd part of 3v+1.
  [map: ordinary Collatz and Syracuse]
status: proved
tier: 0
depends_on: [L13778, L13795]
created: 2026-12-20T04:11:06Z
updated: 2026-12-22T20:57:32Z
---

# theory/models_computation/tao_power_rate/L14009_variable_inversion_density

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_proof|_proof]]: First crossings supply incomparable receivers with a large reciprocal
sum. A timed count and a harmonic count use that sum in different ways.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/adaptive|adaptive]]: The second duration depends on the first mark count. Testing several
continuations on each endpoint gives exponents 25908 and 26102.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/address|address]]: A sumset estimate on thirteen-mark words gives lower bounds on
reaching the 41-trit address before adjoining the next 559 trits.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/averaged|averaged]]: Choosing a binary move before averaging over the ternary slices
allows a discount based on the number of missing headers.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/band|band]]: A mass bound and an entropy bound for the same binary split give the
timed count through log base two of N equal to 769037.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/charged|charged]]: In the two later opening tests each mark count pays for the span
of its own carries. The first 26 bits still use a restricted summand.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/coarse|coarse]]: An 800-bit preparation gives a second receiver test with spectral
bound .143852. This test uses one binary cut below 2276 trits.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/comparison|comparison]]: Stationary reversal gives product moments and the cost of the
first count. Two binary likelihood inequalities are inputs.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/continuation|continuation]]: A table of starting deficits and the eighteen-class transfer give
165 continuation bounds on the same receiver family.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/deadline|deadline]]: A discrepancy at most 26119 turns a path from a receiver into a
timed count under a weaker lower bound on its logarithmic size.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/digits|digits]]: Two quantiles control each binary shift. Concave interpolation and
the conditional counts give the profile for the last 322 policies.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/discard|discard]]: Counting odd endpoints of stopped paths bounds the total number
of exclusions at a fixed input by 13009.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/early|early]]: Overlap and a centered comparison give threshold 4.755. Revised
arrival windows and direct prices lower it to 4.352.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/eighteen|eighteen]]: A single bound controls exclusions across opening counts. The
limiting and timed exponents are 42608 and 42802 respectively.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/_index|evidence/]]: Integer and interval checks for the binary rows, the tree estimates,
all six sweeps and the final exponents.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/five|five]]: The two layouts of a 186-step row control the noise left by a 31-step row.
The remaining interval comes from five copies of the short translations.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/fourbits|fourbits]]: Splitting into sixteen fibers reduces the expansion estimate to
155 pairs of histograms and a variance comparison under tilting.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/growth|growth]]: Three short tests control the loss in a longer binary comparison.
The result gives starting cells for both transfers.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/headers|headers]]: Header coverage for 1 through 22 odd inversions and the integer tests
for the binomial profiles of the 342 policies.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/inputs|inputs]]: Each proof uses the same set for its lift and its counting input.
Each timed estimate specifies its clock level and discrepancy.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/interval|interval]]: A sumset with a small fraction of holes controls the entropy
cost of the first window for either output digit.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/lift|lift]]: An auxiliary label and an integer representative allow every row
to act without changing the low bits used by later rows.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/limit|limit]]: Spacing of odd sources pays for the change of precision in L13795.
Odd harmonic mass gives a factor greater than 2^(-72) per reciprocal sum.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/masks|masks]]: Retaining residue information improves the minimum weight per slice.
The power test includes the crossing of each polygon with its constant.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/native|native]]: The native prefix integrals and two binary cutoffs give the score
comparisons for every extension of a successful residue.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/near|near]]: Four translations cover most of an interval. One summand also
accounts for the information in the five initial trits.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/nested|nested]]: The conditional probability of success on 1800 additional trits
supplies 13218 bounds on fine residues.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/opening|opening]]: The sweep reaches 690.953125 bits at 7073 trits and 147436 shortcuts.
Pairing the branches gives exponents 140795 and 140989.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/paired|paired]]: Two side branches share a single unknown trit. A power mean
controls the sum of their weights before the split.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/peak|peak]]: Distributing weight among high completions gives a second lower
bound when the input has a large maximum.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/quantiles|quantiles]]: A bound on all quantiles leads to a convex maximization with a
finite list of vertices. A four-mark prefix supplies additional starts.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/receivers|receivers]]: The forecasts must hold on every extension of an accepted residue.
The choice of binary cuts depends on the preparation.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/segments|segments]]: A weighted sum over possible segment starts bounds the cost on the
actual partition. More than .16 of the mass meets both tree bounds.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/six|six]]: A mean over six prescribed output classes and a geometric sum over
mark counts give the conditional exponents 48938 and 49132.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/sweep|sweep]]: The entropy cost of choosing a row gives a recurrence for failure probabilities.
At 7108 trits and 170686 shortcuts the deficit exceeds 739.9 bits.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tangent|tangent]]: A convex variational estimate survives mixing histories. The
modified deficits telescope, leaving a single loss at the first endpoint.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/terminal|terminal]]: Choosing the terminal date before comparing the active masses
allows a discrepancy of 13119 at a smaller clock level.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tilted|tilted]]: A change of variance function improves the starting bounds when
very few inputs fail. The last window uses a profile of radius 14.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tree|tree]]: A power mean at depth 20 controls a reference process. Summation
over actual starting integers transfers the segment bounds to the tree.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/variance|variance]]: At 6860 trits and 103757 shortcuts the deficit exceeds the required
662.0205 bits. The resulting exponents are 97425 and 97619.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/weighted|weighted]]: Weighting the head collision by the count displacement bounds
the loss in the terminal test for horizons from 960000.

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/windows|windows]]: Entropy gains over three windows bound the initial smoothing cost.
The main path starts with five doublings.

***

**The inverse tree gives a lower bound for the density of visits
to one and a count at every scale with two deadlines.**

## Statement

An ordinary Collatz step halves an even integer and sends an odd
one to $3v+1$. A Syracuse step sends odd $v$ to the odd part of
$3v+1$. Let $\rho$ be the natural density of positive integers
visiting one. For a positive integer $N$ count the odd integers
$v\in(N/3,N)$ that visit one within both
$\lfloor10.42818\ln v\rfloor$ ordinary steps and
$\lfloor3.47606\ln v\rfloor$ Syracuse steps. Call this count $A(N)$.

Fix the [common receiver family and starting bounds](continuation.md)
at six precisions. Assume the indicated transfer hypotheses and
the [binary comparison bounds](comparison.md). Under
the [central mass and shape hypotheses](inputs.md) the natural
density satisfies
$$
 \boxed{\rho>2^{-25908}}.
$$
Under the [visit pack hypothesis at level 135000](terminal.md) the
timed bound is
$$
 \boxed{A(N)\ge\lfloor N/2^{26102}\rfloor\quad(N\ge1)}.
$$
Each counting hypothesis must hold on every extension of an
accepted residue. The limiting estimate does not need the pack.
The [two tests at threshold 4.352](eighteen.md) with their own
inputs give $42608,42802$. For the tests at $4.755$ the [proof guide](_proof.md) gives
$48938,49132$ and $97425,97619$. It also covers the two earlier
[input sets](inputs.md).

## What it says

In each proof one family of incomparable lifts gives both estimates.
The [adaptive count](adaptive.md) chooses the second sweep length
after observing the first mark count. The remaining trits determine
which continuations are available. Trying them in order of cost
uses their individual failure bounds even when failures overlap.

The [eighteen-class estimate](eighteen.md) keeps the final class
modulo 27 through a comparison of binary words. This makes
it possible to bound [all discarded openings together](discard.md).
The two receiver tests supply alternative paths. Only the better
bound at each cell enters the recurrence.

The [six-state proof](six.md) compares a whole binary word at once.
Opening words can end in any unit class modulo nine. This lets
the proof use the mean over the six classes. Summing over opening
mark counts also removes the cost of specifying a split between
the opening and the rest of the word.

As in the [variance proof](variance.md), each path chooses its
receiver precision. A path can save up to 170 ternary digits
by accepting a shorter address. The proof needs a guarantee for
every extension since the higher digits of a chosen lift need
not be uniform.
The finite argument counts starts in the specified
interval. The limiting argument can count all sufficiently large
numbers of odd departures and sum reciprocals. This saves 194 bits.

## What it does not give

The result concerns target one. It gives neither density one nor
the exponent 25908 for every timed interval. It does not provide
counts in prescribed classes or at the exact critical deadlines.

## What was on file and what is new

For target one, L13795 gives at least $N2^{-3750000000}$ odd visitors in
$(N/4,N)$ once $\log_2 N\ge3750000000+2^{27}$. Thus it gives
$\rho\ge2^{-3750000000}$ by taking the limit. Its all-scale
floor uses exponent $3750000000+2^{27}=3884217728$, also stated
with the simpler $2^{32}$. Its coefficients $3/\ln(4/3)$ and
$1/\ln(4/3)$ are slightly smaller, and it allows other targets
and prescribed ternary classes. The improvement here concerns
the numerical lower bound for one at the displayed deadlines.

**The search behind "new".** A search on 2026-12-20 UTC covered
the ledger, theory, research, problem pages and library cards for
first visits, positive density, Banthia, the two decimal clocks,
$3750000000$, the iterated powers of two and the exponents
388478, 414806 and 180300. The previous version of this card
gave 97425 and 97619 before the six-state calculation. This comparison is internal to the
corpus. No literature search or priority claim is intended.

## Standing

Tier 0 for the implication. The [[research/g2_divergence/positive_density_constant/variable_inversions|report on the working notes]]
records the provenance and scope of the second reading. The source
writers and their models are unspecified. A separate GPT-6 reader
read the arguments independently of the GPT-6 card author and
did not write the source notes. The card author derived the
transport inequality, the clock recurrence, the tree estimates
and the two counts from the stated inputs. For the six-state
extension a separate GPT-6 reader also checked the comparison
independently of the writers and the card author. The card author
derived the tilted variance test, the six-class comparison with
padding after the sweep, the two opening bounds and the count
from the shorter pack. For the eighteen-class extension a further
independent GPT-6 reader read the source argument. The card
author derived the three-trit transfer, the exclusion cost and
the count with the corrected transition scale, and replayed
both starting tables and the finite comparisons.

The [prefix estimates](native.md), [second projection](coarse.md)
and [two calendars](early.md) explain how the working proofs
obtain the lower thresholds. The underlying profile, arc,
projection, active comparison and crossing laws were used
as inputs. The card retains the pointwise counting assumptions
on the indicated sets. There is no independent verification
record or Lean proof of this implication.

**Dependency roles.** For the limiting clause,
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b) supplies natural density for the invariant basin]]
and [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 supplies the comparison across ternary precisions]]
through equation (11) of its counting argument at test one.
Both are tier 0. The [external inputs](inputs.md) state the precise
roles of Banthia's ledger, binary expansion and counting results.

## How to verify

Read [the proof](_proof.md) alongside the [input list](inputs.md).
The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/_index|finite replay]] checks the
finite inequalities, including the continuation recurrence. Its
reduced mode omits the large calculations.

## Roadmap

For the adaptive count, verify the starting deficits from the
seven projections, the binary predictor estimates and the
[weighted clock comparison](weighted.md) on the indicated family.
The limiting count also needs the [central mass and shape](inputs.md)
for every representative in that family, including the offset
condition starting at $59/64$. The timed count needs the
[visit pack](terminal.md) on that family.
For the two-test bound, check the cited external laws against
the two preparations and the revised calendar. In particular
check the passage from the forecast to the central mass and to
the [shorter pack](deadline.md) on every extension in the union.
The support, correction and expansion inputs also require verification.
The earlier proofs retain their own [input lists](inputs.md).
The [[research/g2_divergence/positive_density_constant/_index|explicit density problem]] also asks about
targets other than one.
