---
name: theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction
desc: |
  In dimensions one, two and three, no value of the form L(n) plus the
  squared norm of a real affine binary state is non-increasing along the
  shortcut map: for every start and every pair of real affine maps the
  value rises at some integer. So the signed affine construction with
  its four invariant sets has no instance in dimension at most three.
  Dimension four and higher are open.
tags: []
sources: []
id: L13518
statement: |
  T is the shortcut map on the positive integers: T(n) = n/2 for even n
  and T(n) = (3n + 1)/2 for odd n, and L(n) = floor(log_2 n). Let d be
  1, 2 or 3. For every s in R^d, all real d x d matrices A_0 and A_1 and
  all vectors c_0 and c_1 in R^d, put z(1) = s and
  z(2m + i) = A_i z(m) + c_i for every integer m >= 1 and i = 0, 1, and
  W(n) = L(n) + ||z(n)||^2 with the Euclidean norm. Then there is an
  integer m >= 1 with W(2m) < W(m) or W(2m + 1) < W(3m + 2). Since
  T(2m) = m and T(2m + 1) = 3m + 2, this says that W(n) < W(T(n)) for
  some n >= 2. The integer depends on the parameters and no bound for it
  is given. [map: shortcut T]
status: proved
tier: 0
depends_on: [L5334, L5348, L8281, L8283, L8284]
created: 2026-12-01T02:08:00Z
updated: 2026-12-01T02:13:10Z
---

# theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_proof|_proof]]: Proof that the value L(n) plus the squared norm of a real affine
binary state fails a comparison along the shortcut map in dimensions
one, two and three: the setting and the four-set criterion, polynomial
growth of the states at integers prime to three, the case of bounded
linear products, dimension one, dimension two by common triangular
coordinates and two families of integer segments, dimension three by
the invariant flags of a real pair, the controls, and what the
argument uses.

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence/_index|evidence/]]: Exact checks of the finite facts of the proof: the criterion of four
sets, the integers of the growth argument, the identities of dimension
one, the two families of integer segments with an adverse member, the
division test, the loop identities, the four control maps, and a
search for a counterexample on finite sets of rational parameters.

***

## Statement

`T(n) = n/2` for even n and `T(n) = (3n + 1)/2` for odd n, on the
positive integers, and `L(n) = floor(log_2 n)`.

Fix a dimension d, a start s in `R^d`, real `d x d` matrices `A_0`,
`A_1` and vectors `c_0`, `c_1`. The state of a positive integer is
defined along its binary digits:

    z(1) = s,    z(2m + i) = A_i z(m) + c_i    (m >= 1, i = 0, 1),

and the value is `W(n) = L(n) + ||z(n)||^2`, with the Euclidean norm.

**Claim.** For d = 1, 2 and 3 and every choice of s, `A_0`, `A_1`,
`c_0`, `c_1`, there is an integer `m >= 1` with

    W(2m) < W(m)    or    W(2m + 1) < W(3m + 2).

So W rises along T at some `n >= 2`. The integer depends on the
parameters. The proof gives no bound for it.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

**What the proof uses.** Five claims of the corpus, each author-recorded
at tier 0. Two are used beyond their statements, and one only through
its proof.

- [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|L5334 gives integers prime to three that reach a pumped numeral, with nearly fair binary periods]].
  The proof uses it as stated. It also takes two facts from inside the
  proof of L5334, and applies its period calculation to a target with
  several pumped words, where the statement has one. L5334 has a Lean
  proof.
- [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348 gives segments on which the length grows by a fixed factor, with a closed set of endpoint states]].
  Used as stated, and its block calculation is used from inside its
  proof. L5348 has a Lean proof.
- [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281 excludes another readout]];
  its statement is not used. The proof uses the construction, inside the
  proof of L8281, of such segments with a prescribed suffix at both
  ends.
- [[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|L8283 excludes a bounded orbit of the start under the odd map]],
  used as stated. L8283 has a Lean proof.
- [[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|L8284 excludes a nilpotent even linear part]],
  used as stated.

Section 7 of the [proof page](_proof.md) says where each enters.

**On record.** One adversarial reading of the whole argument, made on
2026-12-01 by gpt-6.2-astra, the model that wrote the proof, in a fresh
session charged to break it. Its verdict was that the argument stands.
It checked every section, rebuilt the integer families and the exact
identities with its own programs, and tried to refute the claim on
rational parameters. Its repairs are applied on the proof page:

- in section 4.5, the estimates on the second family of segments hold
  for selected samples and not for every admissible integer, with an
  example where they fail;
- in section 5.3, the interval for the leading block replaces the
  earlier restriction on the parameter;
- in section 5.5, the estimates on stable filters are stated for the
  arithmetic samples and not for every nearly fair word, with an
  example, and a terminal sign is kept in one estimate;
- two precisions in section 5.4, on the block size and on the records.

That reading is not a filed review, so it gives no tier.

**Derived again for this card:** the Setting of the proof page, with the
criterion of four sets, and dimension one (section 3), which needs only
L8283 and L8284 as stated. **Read once and not derived again:** sections
1, 2, 4 and 5. A reader who needs the claim in dimension two or three as
a premise should treat those sections as resting on that one reading
and commission a review.

**What it says.** A value that never rises along T and has finite
sublevel sets would bound every orbit of T. The simplest candidates of
that kind add to the binary length the squared norm of a vector that is
updated by one affine map for each binary digit. The length term makes
the sublevel sets finite for free; the whole difficulty is that the
value must not rise. The claim says that in dimensions one, two and
three it always rises somewhere, whatever the maps and the start. The
proof first shows that such a value would force the states at integers
prime to three to grow at most polynomially. It then compares the
states at the two ends of integer segments along which the length grows
by a fixed factor while the binary words look alike, and goes through
the possible invariant subspaces of a real pair of matrices.

Two steps of the proof hold in every dimension, at the same standing:
the polynomial growth just named (section 1), which leaves the odd map
no expanding eigenvalue on the span of the reached states, and the
exclusion of every pair whose linear parts have bounded products
(section 2). The restriction to dimension at most three enters with the
case analysis of sections 4 and 5.

**Relation to the corpus and to print.**

- [[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326 proves that a weak value with finite sublevel sets bounds every orbit]].
  It gives this claim its meaning and is not used in the proof.
- [[research/models_computation/weak_proper_interpretations/signed_affine_construction|The research page for this construction]]
  asks for maps and four invariant sets. The Setting of the proof page
  shows that such sets would make the value weak, so none exist in
  dimension at most three.
- [[theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/_index|L8282 records one rational model in dimension three that passes selected comparisons and fails]].
  This claim says that every model in dimension at most three fails.
- [[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|L8285]],
  with L8283 and L8284, excludes specified families of maps in every
  dimension. In dimension four and higher they remain the only
  exclusions for this readout.
- [[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|L13517 excludes another object, a certificate against cycles with one strict rule]].
  Neither claim gives the other.
- In print, as the reading reported and not checked for this card:
  Protasov and Voynov, "Matrix semigroups with constant spectral
  radius", classify the irreducible real matrix semigroups in which
  every element has spectral radius one; and Morris, "A stability
  dichotomy for discrete-time linear switching systems in dimension
  two", decides when the products of finitely many complex matrices of
  order two are bounded. Both bear on the linear factors of section 5.4.
  The proof gives its own arguments there and uses neither, and neither
  supplies the comparisons along integer segments.

**What must not be concluded.**

- **Nothing about orbits.** The claim says that one kind of proof of
  boundedness does not exist in low dimension. It says nothing on
  whether an orbit of T diverges or on cycles.
- **Nothing in dimension four or higher.** The case analysis is by the
  invariant subspaces of a pair of real matrices of order at most
  three.
- **Nothing about other readouts.** Only the binary length plus a
  positive definite quadratic form of an affine state is covered. A
  semidefinite form, another function of the state, or a state that is
  not affine in the digits is not.
- **No bound on where a candidate fails.** The proof takes limits and
  does not bound the integer at which a given value rises.

**How to verify.** Read the Setting and section 3 of the
[proof page](_proof.md), which need only L8283 and L8284. Sections 1, 2,
4 and 5 need L5334, L5348 and the proof of L8281 at hand. Then rerun
the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence/main.py

## Roadmap

Dimension four is the first open case: either a start, a pair of maps
and four invariant sets, or a proof that the value always rises. The
invariant subspaces of a real pair in dimension four include two
irreducible planes and an irreducible space of dimension three beside a
line, which the present case analysis does not treat.
