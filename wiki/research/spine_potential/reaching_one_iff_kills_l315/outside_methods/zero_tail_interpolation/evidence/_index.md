---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence
desc: |
  Exact checks of primitive completion minors, mixed determinants,
  natural prefix controls, retained integer auxiliary polynomials,
  independent companion pairs, odd-saturated evaluation lattices,
  depth panels with complete pd certificates and sharp controls,
  iterated quotients, common-orbit absolute bounds, and ternary
  matching with full content, integer defect spaces, a two-place
  positive integral control, signed tail combinations, three-coordinate
  trace minors and the two norms of the literal triangular inverse.
  Finite certificates do not establish a whole-H1 exclusion.
tags: []
sources: []
created: 2026-10-20T22:41:28Z
updated: 2026-10-20T22:41:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/main.py
```

The default and `--quick` checks have identical coverage. The checker
uses exact integers and `Fraction`, the standard library and the shared
evidence harness. It writes no files, uses less than 2 GiB, and normally
takes a few seconds. It verifies explicit coefficients from
`assets/auxiliaries.json`; no lattice-reduction or symbolic-algebra
package is needed to check the witnesses.

The finite trajectory domain is every seed \(1\leq n\leq63\)
at times \(0\leq t\leq48\). It includes 72,119 pairs with
distinct contacts, 1,512 single-zero adjacent pairs, 1,417 consecutive
zero triples, and 252 Veronese determinants of degrees one through
four. It checks primitive normalization, full real gap sums, exact
binary and ternary content, and the integral quotient of the zero
series. Five additional actual natural prefixes realize the run-depth
triples \((4,5,6),(8,9,10),(20,21,22),(20,22,24),(20,30,40)\).
No pd or H1 conclusion is inferred about these finite trajectories.

Seventeen explicit auxiliary tuples are retained. Their coefficients
cancel the asserted formal initial segment, their specialized integer
values have exactly the reported common content, and their elementary
nonvanishing certificates are checked where one is supplied. For each
such certificate the maximal natural-seed bound from the absolute
coefficient majorant is recomputed at its two boundary integers.
An independent cylinder-carry calculation gives the least positive
seed with the same finite parity prefix. Every exclusion bound lies
strictly below that seed. These are finite exclusions for a specified
prefix, not extra information about all its continuations.

Representative values are:

| Word | Construction | Degree bound \(D\) | Contact \(M\) | Primitive exponent \(E\) | Height bits |
| --- | --- | --- | --- | --- | --- |
| Ramp | linear Padé | 16 | 36 | 36 | 22 |
| Ramp | linear Padé | 64 | 129 | 128 | 128 |
| Ramp | linear Padé | 128 | 257 | 255 | 318 |
| Ramp | quadratic coefficient basis | 32 | 98 | 98 | 111 |
| Free valley | quadratic coefficient basis | 32 | 98 | 98 | 576 |
| Ramp | reduced evaluated lattice | 48 | 97 | 97 | 41 |
| Free valley | reduced evaluated lattice | 48 | 97 | 96 | 190 |
| Free valley | reduced evaluated lattice | 64 | 97 | 97 | 71 |
| Free valley | reduced evaluated lattice | 80 | 97 | 97 | 35 |
| Natural seed 27 | reduced evaluated lattice | 80 | 97 | 97 | 88 |
| Ramp | odd-Hankel Padé | 66 | 132 | 132 | 135 |
| Free valley | odd-Hankel Padé | 65 | 130 | 130 | 531 |

The contact \(M\) is the guaranteed formal order; the actual order
may be larger. Here height bits means the bit length of \(\max_j|a_j|\), not
an estimate for a matrix's coefficients. The ramp and free-valley
words are defined, and their whole-future H1 property proved, in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|the positional controls]].
They are not asserted natural realizers. The last free-valley
certificate excludes natural seeds through 3,959,717,730 having its
specified prefix; the natural-27 certificate excludes through 26
and leaves 27, exactly as its divisibility requires.

Four of the witnesses use odd Hankel orders: 22 and 66 for the ramp,
and 21 and 65 for the free valley. The checker verifies oddness of
the exact Hankel determinant modulo two, the Padé degree restrictions,
the odd denominator at specialization, and the absence of binary
content loss. The higher listed orders still fail the real majorant;
removing that loss alone does not bound height. The infinite supply
of such orders under natural H1 is established by the written
recurrence argument, not by this finite sample. A separate finite
check confirms the odd-support control used to reject an inference
about consecutive orders.

Two additional triples of integer auxiliary tuples are in
`assets/projection_bases.json`. For the ramp and free-valley prefixes,
at \(D=48,M=97\), each evaluated three-row determinant has binary
valuation exactly 97. The checker verifies the complete polynomial
contact and the literal determinant. The written Cramer's-rule
argument then proves that, after odd content is removed, their
images contain every primitive vector of the ordinary congruence lattice.
Thus these finite successes do not carry an additional value
constraint merely because \(D<M/2\).

The kernel basis probes use exact formal coefficient cancellation.
The reduced-lattice probes choose integer combinations of such
tuples to shorten their evaluated coefficients. The witnesses are
the output of a finite search, not an optimum or a universal bound.
The cycle word \((10)^\infty\) separately checks that infinite
formal contact can give zero at a natural seed. Thirty-six small
integer constructions check the full projected-lattice image when
\(D=M\); the general statement has its written proof in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|auxiliary construction]].

The universal algebraic identities and H1 controls rest on their
written author arguments. The finite checks award no independent
tier. The companion below has proved target nonvanishing, but no
whole-H1 height or actual-value upper bound is established.

Nine additional pairs are retained in `assets/companion_pairs.json`.
The companion leg checks the two integer polynomial tuples, their
formal contacts, their exact monomial determinant, full primitive
evaluation content, and exact binary and ternary determinant content.
It verifies every recorded change of integer basis and reconstructs
integer polynomial preimages of the saturated rows by Cramer's rule,
checking that their clearing denominators are odd. For a derived row
with even content, removal of that content lowers its available binary
exponent by precisely its valuation; no such loss is silently discarded.
The displayed finite bounds use the retained rows at their common
unreduced exponent and are checked at both endpoint integers.

The five natural controls are \((n,r)=(2,1),(1,2),(72,3),(48,4),(19,6)\).
The other four are the ramp at \(r=22,66\) and free valley at
\(r=21,65\). The natural-72 pair checks that a normal Padé value can
vanish at the natural target while its first subsequent formal error
is nonzero. The free-valley order-65 determinant is checked to have
1,010 bits, too large for an integer basis change alone to give two
rows below \(2^{129}\). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|companion account]]
states the exact scope of these tests. Neither the second-minimum
criterion nor the infinite existence of companions is inferred from
finite evidence; their proofs are in the mathematical pages.


Each companion also has its first formal error coefficient checked
to be odd in degree \(M=2r-1\). This proves exact binary valuation,
rather than only divisibility, at every compatible natural target.
Eighteen further rows, two per pair, are specified by integer
combinations of the reduced and saturated bases and then full
primitive reduction. The checker verifies their odd denominator,
the residue modulo \(2^{M+1}\), and a reconstructed auxiliary
preimage with an odd first error coefficient. Their one-row
majorants are checked against the least positive seed of the full
\(M+1\)-bit prefix. These tests cover the parity-constrained
shortening operation; they prove no uniform H1 height margin.

For the same five natural controls, the checker also reconstructs the
positive integral quotient and computes its Hankel determinants by
exact elimination. It checks both
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants|mixed quotient identities]],
the table of signed determinant values, and all binary and ternary
normalization of the resulting odd integer. These small cases include
a nonzero normal value, zero normal values with nonzero formal errors,
and both signs of the companion quotient. They do not test an H1
estimate for that quotient.

The further controls in `assets/depth_panels.json`, checked by
`util/depth_checks.py`, cover the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants|fixed-prefix near-geometric failure]]
and the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|depth-aligned determinant construction]].
Four lifts of the actual seed 72 retain its six-bit interpolation
prefix. Their exact quotient ratios approach the geometric ratio while
their normalized companion values increase in absolute value. The
checker reconstructs the orbit coefficients and the actual values.

Four selections on the orbits of 4, 25, 27 and 523 are checked through
their observed entry into the known cycle. The cycle gives a proved
infinite-tail bound on the score, so their pd certificates cover the
entire future. They are terminating controls, not H1 examples. They
include the zero-depth exception, both determinant signs, and equality
in the ternary lower bound. The local rows are also checked against their
actual shifts of the original orbit's zero and quotient coefficients;
the sparse common-orbit minor has its exact ternary content checked. Two further pairs of independent positive
states check primitive row content when the odd cores contain three,
including a core divisible by nine. No common-orbit claim is made for
these pairs.

The depth lifts use exactly \(D=0,4,128,132,256\). All five check the
literal residual matrix, coefficient row, signed determinant and full
binary and ternary content. For the three with \(D\geq128\), the
checker verifies the positive initial odd runs and the exact
infinite-tail score comparison used to prove that each state is pd.
The written argument covers every multiple of four at least 128;
these finite checks are controls for that argument. The lifted pairs
are not asserted to lie on a common orbit or to satisfy H1.

The ramp check reconstructs 38 residual rows from its actual symbolic
word and compares the coefficient solution with a separate recurrence.
It retains the complete list of nonzero coefficients in that window,
after division by \(2^j\). The infinite-support argument, growing
ternary divisibility, and resulting unboundedness of the normalized
coefficients have written proofs. Finite coverage is not their warrant.
Two further controls in `assets/additional_relations.json`, checked by
`util/relation_checks.py`, test the proposed
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/additional_relations|additional relations]].
The seed-3 calculation checks its exact zero-series prefix, complete
rational-function identity, and specialized second value \(-112/9\).
This is an actual natural trajectory, with no H1 assertion. The
bounded-coefficient control checks 64 coefficients, its binary residue
through 64 bits, a positive real interval using a geometric tail, and
the lower bound on the real terms of its quotient. Its coefficients
are deliberately not a Collatz zero series. The infinite-value and
factorial-gap irrationality arguments are written proofs, not
conclusions inferred from these finite checks.

The further inputs in `assets/matching_controls.json`, checked by
`util/matching_checks.py`, cover two changed estimates. Five terminating
orbit panels, including rank one and the zero-depth exception, reconstruct
the normalized rows directly from the actual map. Exact permutation
expansion is compared with the integer determinant. The compulsory
first-zero product and the full absolute sum are checked as rational
numbers. The universal
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/common_orbit_bounds|absolute-bound obstruction]]
has its written proof; these finite controls do not assert real-series
convergence or H1.

For all nine existing companion pairs, the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_matching|ternary matching leg]]
checks the exact finite trace formula, both evaluations of the polynomial
determinant, and the trace factor in the evaluated common content.
Five natural controls retain the complete matched primitive rows,
including two exact roots. Eighteen scalar repairs check the unchanged
primitive direction and its degenerate cases. Nine integer repairs with
one extra degree retain the companion's odd first error and nonzero
value, while returning the same primitive companion after reduction.

Finally nine matched polynomial preimages are reconstructed from the
old saturated exact-error rows. The checker verifies their complete
coefficient contact, degree bounds, odd constant, odd first error,
matching at both evaluations, exact common content, and the retained
ternary valuations. It independently recovers the two linear
multipliers from polynomial determinants. The four positional controls
use a positive integer representative of their finite target residue;
no natural realization of the infinite H1 words is inferred.
The full-image result rests on the written construction and proof,
not on a finite sample or an assumed saturation algorithm.

The inputs in `assets/controlled_matching.json`, checked by
`util/controlled_matching_checks.py`, retain two complete integer
approximation spaces. Their coefficient prefixes are reconstructed
from the actual orbits of 72 and 3. Unit determinants check that the
displayed kernels cover every integer solution, and explicit integer
combinations generate both coordinate axes of the joint image.
The exact defect indices are nine and one. Both retained defect
witnesses have their complete evaluated content removed. The seed-3
witness also attains the least raw target size in its unit-defect
class. All eight basis and witness pairs check the finite conditioning
identity and its same-natural-orbit inequality. These are terminating
natural controls, with no H1 assertion.

The same asset retains sixteen blocks of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_carrier|changed-carrier two-place model]].
The checker verifies the congruences and minimal positive carriers,
every state and positive integral quotient coefficient through position
215, exact binary prefix contacts, and the complete ternary prefix
units and valuations. An explicit bound on the infinite real tail
places the real value strictly between 92 and 93. Two retained
polynomial pairs check odd first errors, the modified finite trace,
and the primitive height floor after full content removal. One pair
retains a positive ternary floor and loses two binary bits to evaluated
content. The model's infinite H1 property and universal norm obstruction
have written proofs; neither is inferred from a finite prefix. This
model changes the zero-step carrier and is not a Collatz orbit.
The replay also checks the shifted ternary targets: only the initial
tail has value \(-1/2\). The cofinal-tail rigidity statement for
positive integer carriers has its elementary written proof.

Three further controls transport local approximation pairs through actual
prefixes: seed 6 to 3, seed 144 to 72, and seed 25 to 19.
The last uses the retained order-six companion. Their complete global
formal contact, both evaluated coordinates, target and trace, and full
common content are checked. The seed-6 transport changes the local unit
defect to \(-511\) after primitive reduction. The written general
transport identity shows why its added ternary factor is already common
content; the controls do not rule out signed combinations of several rows.

The inputs in `assets/joint_tail_norms.json`, checked by
`util/joint_tail_checks.py`, cover the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/joint_tail_norms|joint-tail and third-coordinate constructions]].
Four signed combinations on seeds 6, 25 and 27 independently reconstruct
the local series and the transported global polynomials, then verify
their complete contact, target values, traces, and full evaluated gcds.
Three are nonzero. The fourth is the exact relation
\(F=X+3X^2F_2\) on seed 25, so its zero polynomial and zero
evaluated pair are explicitly rejected as a nonzero certificate.
The controls include common content larger than the guaranteed ternary
factor; none infers natural H1 from a prefix.

For all nine retained companion inputs, the new checker constructs the
degree-lowered pair and its monomial multiple. Polynomial multiplication
checks both exact pair minors; separate integer matrix elimination checks
the third-coordinate factorization. Polynomial coefficient content and
all three evaluated row contents are computed separately. The complete
binary and ternary valuations and the remaining integer core are retained,
including the 1272-bit core of the free-valley order-65 control. Five
natural cases also check the target-column substitution on the same
integer determinant. The other four are word controls only.

The same asset covers the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/inverse_norms|real and arithmetic norms of the unit-triangular inverse]].
The literal ramp is reconstructed through all 38 sampled row horizons.
All 703 off-diagonal transfers are checked by both the finite interval
sum and the difference of residual entries, and after exact conjugation
by the integer weight. The checker verifies the signed recurrences,
the exact real row and inverse majorants, the complete retained list
of nonzero normalized coefficients, and the first arithmetic row sum
120. It also compares the rank-eight integer residue bound 56 with
the absolute expression \(23389/64\). The infinite summability,
divergent weighted row sums, and unbounded ramp coefficients rest on
their written arguments, not on the finite replay.

The full entry point reports 57 check groups. None proves the required
whole-H1 real bound.
