---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/report
title: Focused examination of L4404 and L4405
desc: A refutation-failed focused review of the frozen conditional consumers, with
  exact scope, independence facts and no tier assertion.
tags: []
sources: []
created: '2026-10-26T20:26:18Z'
updated: '2026-10-26T20:26:18Z'
---

# Focused examination of L4404 and L4405

**Verdict: refutation-failed for L4404 and refutation-failed for L4405,
within the focused scope below.** The supplied arguments establish their
conditional implications. The examination found no false statement, defective
inference, or missing hypothesis in that scope. This is neither a tier
assertion nor a grade. It does not establish the analytic hypothesis for a
general shortcut orbit.

## Subject

The examination took place on **2026-10-26 UTC**, using the prepared
extraction identified as frozen on **2026-10-26 at 19:10:22.593874 UTC**.
The original repository subjects are:

| Claim | Original subject | Examined portion | Retained exact extraction |
| --- | --- | --- | --- |
| L4404 | wiki/theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index.md | statement field | [statement](../../assets/consumer_review/subject/L4404_statement.md) |
| L4404 | wiki/theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_proof.md | supplied proof, excluding frontmatter | [proof](../../assets/consumer_review/subject/L4404_proof.md) |
| L4405 | wiki/theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index.md | statement field | [statement](../../assets/consumer_review/subject/L4405_statement.md) |
| L4405 | wiki/theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_proof.md | supplied proof through the logarithmic inequality, excluding frontmatter and the terminal controls/application section | [proof](../../assets/consumer_review/subject/L4405_proof.md) |

All four retained mathematical files were read in full. All their stated
implications and the displayed finite-prefix energy bound were examined.
The extracts carry their supplied omission markers. No result below covers
the omitted terminal remarks, other card text, author evidence, or any
correction written after this frozen subject.

The commissioned question was whether the L4404 rationality argument and
the L4405 analytic-to-orbit implications are valid conditional consumers.
The independent derivations are in [derivations.md](derivations.md).
The exact adversarial witnesses and their outcomes are in
[attacks.md](attacks.md). [instructions.md](instructions.md) gives the reconstruction
and checking instructions.

## Independence and actual reading

The examiner entered a fresh review context, was neither an author of nor
a collaborator on the subject, and had not previously built on it. The
assignment was charged to refute the frozen claims, with no prior favorable
verdict supplied. The disclosed reviewer model was gpt-6-astra.

The reported mathematical reading was limited to the supplied subject
description and the four extracts above, all read in full. No author
notebook, prior report, author computational evidence, mathematical
steering, external literature, or other mathematical file was accessed.
There was no known excluded mathematical exposure. The account rests on
the actual reading history, not merely on the intended isolation.

The examiner read the extraction rather than opening the original
repository subject files. Source-to-extraction provenance was supplied
with the examination subject; the examiner did not independently reopen
the full source cards to repeat that extraction. The retained copies were
checked byte for byte against the supplied extracts, and their identities
were checked again on continuation.

The permitted nonmathematical reading concerned repository claim,
verification, evidence, and research conventions and examination
instructions. Its examples were not used as mathematical premises and its
links were not followed. No mathematical program, repository runtime
module, Lean build, corpus gate, or subject edit was used. The work consists
of independent derivations and exact hand-checkable witnesses. There is no
executable keeper or numerical output on which the verdict depends.

## Exact assumptions and restatement

Circle measure means normalized measure on the unit circle. H2 uses the
usual nonnegative Fourier coefficients with square-summable coefficient
norms. Products in the coefficient identities are ordinary pointwise
products in u.

**L4404.** For every nonnegative t, f_t is an integer polynomial in u.
The measurable coefficient functions h_t,g_t have finite total squared L2
energy, satisfy the finite time-convolution relation
g_t=sum_{j=0}^t h_j f_{t-j} almost everywhere, and have
integral log|h_0| greater than minus infinity. These hypotheses imply that
the formal time series with coefficients f_t is rational over Q(u).
No initial analytic convergence in time is assumed for this parameter
statement.

Its bidisk consequence assumes that the same series is analytic on the
bidisk and has a nonzero analytic multiplier h such that h and hF are both
in bidisk H2. It concludes the same rationality. Nonzeroness does not mean
that the original time-zero coefficient or h(0,0) must be nonzero; the
first nonzero time power is removed in the proof.

**L4405.** Fix one positive integer n, one odd integer a>=3, and one
c in {-1,1}. Every x_t is the iterate of this same n under the specified
shortcut map, and the whole orbit stays positive. Every F_N is the
length-N prefix of that fixed sequence. The four properties are:

1. This orbit is bounded.
2. Its graph series F is rational over Q(u).
3. Along some N_j tending to infinity there are polynomial multipliers
   h_j with h_j(0,0)=1 and a finite uniform bound on the combined squared
   H2 norms of h_j and h_j F_{N_j}.
4. The lower limit of the integrals of log(1+|F_N|^2) on the two-torus
   is finite.

The claim asserts equivalence of these properties. For any valid preperiod
K and period p, with K>=0 and p>=1, it additionally asserts total energy
at most 2+2K+2p for h=1-s^p at every N>=1.
The analytic bounds in properties 3 and 4 are hypotheses in the respective
directions. The examination does not assume or prove them for an orbit
whose boundedness is unknown.

## Findings for L4404

The finite filtered-Hankel identity is valid with algebraic transposes.
An independent rectangular-sum expansion accounts for both tails and the
rank-one correction. The size-one and symbolic size-two cases check the
boundary indices and the absence of complex conjugation
(derivations, Section 1).

The integrated estimate uses only the two stated L2 coefficient norms.
A finite-head/infinite-tail bound proves A_N(b)/N -> 0 for each fixed b.
Finite-matrix nuclear/Frobenius inequalities and Cauchy--Schwarz then prove
delta_N -> 0. No bounded Toeplitz multiplication operator is implicit.
The admissible unbounded-operator example in attack D tests that distinction.

The crucial separation is quantitative: a nonzero integer determinant
polynomial P_N forces delta_N >= exp(2 integral log|h_0|)>0.
Polynomial roots on the circle cause integrable logarithmic singularities,
not an exception. The lower logarithm of h_0 and its L2 norm make the
integrated logarithmic inequalities legitimate. Consequently all sufficiently
large determinant polynomials vanish identically, with one common size
threshold. The proof does not substitute almost-everywhere rationality of
varying orders for rationality over Q(u) (derivations, Section 2).

The recurrence step also survives. The first nonzero residual at ell
would give a leading determinant of size ell+1 equal to a nonzero
old determinant times a signed power of that residual. The simultaneous
column transformation is unit triangular, its upper right block is zero,
and its lower right block has exactly the needed first antidiagonal.
The zero series and initial zero coefficients are covered separately.
Attack A shows why an earlier zero streak would be insufficient; the frozen
argument does not make that inference (derivations, Section 3).

The bidisk reduction preserves both H2 norms after removal of an initial
time power. A coefficientwise L2 boundary construction and Jensen followed
by Fatou establish the finite logarithmic mean of the nonzero spatial
coefficient. The finite polynomial convolutions pass to those boundary
values. Attack H covers boundary zeros and a multiplier whose original
time-zero coefficient vanishes identically (derivations, Section 4).

**Strongest attempted breaks.** Attack B has square-summable rational
coefficients 1/(t+1), with every leading Hankel determinant nonzero despite
delta_N -> 0. It fails the integer-polynomial hypothesis. Attack C has
integer polynomials (1-u)^{t^2}, a nonzero multiplier supported on a
small arc, and finite total energy, but its series is nonrational.
It fails precisely the logarithmic hypothesis in the parameter statement.
These are exact counterexamples to the proposed weakenings, not to L4404.

**L4404 outcome: refutation-failed.** The independent derivation establishes
the supplied parameter implication and its supplied bidisk consequence.
No additional hypothesis is required by the checked argument.

## Findings for L4405

The actual shortcut dynamics supplies the needed extra restriction on
integer graph series. An unbounded deterministic positive integer orbit
cannot repeat a state and therefore tends to infinity. A fixed length-j
branch composition has slope a^o/2^j, which differs from one because a is
odd. The finite-word intercept is bounded for each fixed j. This yields
|x_{t+j}-x_t| -> infinity. A rational graph series gives a fixed polynomial
recurrence; its finitely many shifted monomial supports are then disjoint
for large t and cannot cancel (derivations, Section 5).

For normalized Hardy fits, a diagonal limit of the square-summable
coefficient arrays directly reconstructs h and g. The coefficient at
(0,0) remains one. Every coefficient of the product relation is a finite
sum whose indices stabilize because all prefixes come from the same orbit.
Thus g=hF is established without multiplying weak limits in general
(derivations, Section 6).

The time outer factors are well-defined with the stated bounds. Their
positive real time-zero coefficients are essential. Weak-star extraction
preserves the nonnegative time frequencies and the finite convolution
relations. The integral of -log on real functions in [0,1] is a supremum
of continuous affine functionals obtained from bounded measurable simple
dual functions. It is therefore weak-star lower semicontinuous, so the
logarithmic bound prevents the limiting multiplier from vanishing.
The parameter version of L4404 applies. Analyticity in u, a special
boundary trace, and pointwise uniform lower bounds on the multipliers are
not required (derivations, Section 7).

The finite-prefix energy bound counts both terminal and initial rows.
For N>=p its product energy is exactly

$$
2p+2\,\#\{t:p\leq t<N,\ x_t\ne x_{t-p}\},
$$

and at most 2p+2K; for N<p it is 2N. Adding the squared norm 2 of
1-s^p proves the claimed bound. Iterated one-variable Jensen is valid
even when a polynomial has an identically zero exceptional boundary
slice; the integrability argument is supplied before Fubini is used.
This proves the logarithmic inequality and closes every stated direction
(derivations, Section 8).

**Strongest attempted breaks.** Complex phase oscillation can send
multipliers of modulus one weak-star to zero, and varying finite marked
sources can lose the intended graph altogether. Attack E exhibits both
mechanisms exactly. They fail, respectively, the positive-real constant
coefficient produced by the outer factor and the fixed-source requirement.
The artificial positive integer sequence x_t=2t+1 in attack F satisfies
all three analytic properties with total fit energy 4 while being
unbounded. It cannot be an orbit of a permitted shortcut map and fails
the fixed-lag separation. This checks that the actual dynamics is a
load-bearing hypothesis.

**Controls.** Direct substitution verifies positive signed cycles and
quinary cycles in attack G, with their exact energies. The specified
multiplier attains the stated bound for the signed fixed point and for
the stated transient three-cycle example. These controls produce no
contradiction and support no assertion about other quinary orbits.

**L4405 outcome: refutation-failed.** All four supplied properties are
equivalent under the stated fixed-orbit hypotheses, and the additional
all-N energy bound follows. The conclusion is conditional on the analytic
hypothesis in each analytic-to-orbit direction.

## Dependency reading and order

The dependency reading on 2026-10-26 used the supplied statements and
proofs, rather than relying only on the manifest's dependency list.
The order is:

1. L4404's parameter statement, then its bidisk consequence.
2. L4405(iii) => (ii), consuming that bidisk consequence.
3. L4405(iv) => (ii), consuming the parameter statement.
4. The orbit recurrence argument and finite-prefix construction close the
   remaining L4405 directions without another corpus claim.

This order is acyclic. There are no external corpus premises whose live
standing is needed for the commissioned product. No live ledger or tier
was read, inferred, or asserted. The standard matrix, Fourier, Hilbert-space,
Jensen, weak-compactness, and field-algebra steps used in this order are
explained in the retained derivations. The analytic antecedents are assumed
where used; they are not certified by reviewing their consumers.

## Limits and reproducibility

The result covers the four retained extracts only. It is a focused
mathematical examination, not a tier audit, a grade, a literature or novelty
assessment, or a proof of L528. The omitted card metadata and terminal
application remarks were not examined. No author computation was supplied
or replayed. No bound uniform over all starting integers, recurrence-order
bound, or quantitative rate of determinant decay is claimed.

The reasoning is mathematical rather than experimental. All exact witnesses,
their calculations, and the universal arguments are retained; finite
controls are not extrapolated to infinite statements. No missing input or
unfinished implication remains within the commissioned scope. The package
requires no private archive, runtime module, generated table, or installed
mathematical software. An ordinary clone retaining this package contains
the exact assessed extracts and everything needed to reconstruct the
assessment, as described in its instructions.
