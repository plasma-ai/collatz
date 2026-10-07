---
name: theory/models_computation/L90_polynomial_trajectory_impossibility
desc: |
  L90 (polynomial trajectory impossibility): no termination measure
  for D on any step-closed set containing the encodings, with values
  in Q>=0, has an eventually per-residue-polynomial encoding
  trajectory t(n) = P_r(n) (deg <= d, n = r mod M) -- ANY degree d,
  ANY modulus M, any coefficients. Lifts L51 (the d = 1 case) by
  degree monotonicity, degree-drop at chain bottoms, and a
  primitive-root flood closure; transfers to MS boundary
  trajectories (K3'). Proved; map: shortcut T via the L17 bridge.
tags: []
sources: []
id: L90
statement: |
  Conventions: D, the encoding a^n, the shortcut map T, and the
  segment inventories (i)/(ii) are as in L17 (map: T computed
  natively by D via the L17 bridge). A termination measure for D on
  a step-closed set S containing every encoding is as in L41 and
  L51: mu: S -> (W, <) into a well-founded strict order with
  mu(step(w)) < mu(w) for every w in S with |w| >= 2; values are
  taken in Q_{>=0} (any rational-valued measure rescales into this
  form; N-valued classes are the special case) -- measures whose
  trajectories do NOT factor through Q_{>=0} with W's order agreeing
  on them are outside this statement. Write t(n) = mu(a^n). Call t
  eventually per-residue polynomial of degree <= d if there are a
  modulus M >= 1, a threshold N0, and for each residue r mod M a
  polynomial P_r in Q[x] with deg P_r <= d, such that t(n) = P_r(n)
  for all n >= N0 with n = r (mod M). Claim: no termination measure
  for D on any step-closed S containing all encodings, with values
  in Q_{>=0}, has an eventually per-residue-polynomial encoding
  trajectory -- for ANY degree bound d, ANY modulus M, any
  coefficients. Corollaries: (K1') for all M, M' >= 1 and all d, no
  measure on the L18 canonical states with mu(shape(i, j))
  polynomial in (i, j) of degree <= d and rational coefficients
  keyed on (shape, i mod M, j mod M') is a termination measure: on
  the encodings (state S1(n, 0)) such a measure is per-residue
  polynomial with modulus lcm(M, M') exactly, so the claim applies
  -- the whole polynomial-refinement ladder over L43's class dies
  at once. (K2') d = 1 is exactly L51 (the affine case); L51 stays
  the separately proved d = 1 instance (author-recorded at tier 0),
  and nothing here depends on L51's proof. (K3') no macro-step
  certificate Phi in class MS (definition restated on _proof.md)
  has an eventually per-residue-polynomial boundary trajectory
  phi(n) = Phi(S1(n, 0)), under the same factoring proviso (phi
  rational-valued with W's order agreeing on the values).
status: proved
tier: 0
depends_on:
  - L17
  - L18
created: 2026-07-23T18:25:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/models_computation/L90_polynomial_trajectory_impossibility

[[theory/models_computation/_index|..]]

[[theory/models_computation/L90_polynomial_trajectory_impossibility/_proof|_proof]]: Proof of L90 (polynomial trajectory impossibility): leading
coefficients are positive; the halving chain separates values;
degree monotonicity and equal-degree amplification along T-steps;
chain families drop the degree at the bottom; a primitive-root
flood covers every coprime-to-3 class each pass, so the maximal
good-class degree strictly decreases until the endgame
contradiction with the halving chain. K1'/K2'/K3' corollaries
with the MS class definition restated.

[[theory/models_computation/L90_polynomial_trajectory_impossibility/evidence/_index|evidence/]]: Evidence for L90: exact-integer corroboration of the three
load-bearing arithmetic facts (chain families with T-propagation,
oddness and goodness; 2 a primitive root mod 3^B with the
valuation ladder; coprime-to-3 closure under T), the mirror sign
datum (+1 AP carries the chains for T', -1 for T), and mutation
controls. 10 checks; ~0.07 s quick, ~0.09 s full; exit 0 = green.

***

## Significance

The all-degrees kill for trajectory measures.
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
closes the affine (d = 1) case; this claim closes every finite
degree at every finite modulus in one theorem, so no "raise the
degree" escape from the affine kill exists. Through (K1') it also
closes the polynomial-refinement ladder over the per-shape affine
class of [[theory/models_computation/L43_affine_measure_unsat/_index|L43]],
and through (K3') it shrinks the live macro-step search space:
surviving MS boundary shapes must be genuinely non-POLYNOMIAL, not
merely non-affine — they must consume data no fixed modulus
captures (unbounded 2-adic keying, for one), non-polynomial growth,
or values that do not factor through Q_{>=0}. The proof needs
three pieces of machinery beyond the affine case: degree
monotonicity along T-steps, degree-drop at chain bottoms, and a
primitive-root flood closure (2 generates the unit group of Z/3^B,
so every pass covers every coprime-to-3 class and the maximal
good-class degree is a well-founded progress measure on passes).

This is an impossibility theorem, not a certificate, so the sign
gate applies in the derived sense: the proof consumes the
polynomial FORM essentially and derives nothing false on the
mirror rig D' of [[theory/models_computation/L42_cousin_kill_rig/_index|L42]]
(where no measure exists at all, the statement being
vacuous-compatible there). Sign enters through WHICH arithmetic
progression carries the chain families — n = -1 (mod 2^j) for D,
n = +1 (mod 2^j) for D' — which is exactly the sign-gate-visible
datum; see the sign wall on the area chapter.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate kill ladder this claim tops out:
the all-degrees rung above L51's affine kill, and the chapter's
sign wall reads its mirror datum]].

## How to verify

Read [_proof.md](_proof.md); the proof is self-contained given
[[theory/models_computation/L17_tag_system_equivalence/_index|the L17
segment inventories that supply every T-step fact consumed]] and
[[theory/models_computation/L18_regular_over_approximation/_index|the L18
step-closure that (K1') keys its canonical states on]]. Run the evidence:

    python3 evidence/main.py --quick   # ~0.07 s, 10 checks
    python3 evidence/main.py           # ~0.09 s, full grids

Exit 0 means green. The evidence corroborates the three
load-bearing arithmetic facts (chain families, primitive root,
coprime-to-3 closure), the mirror sign datum, and mutation
controls; it is not the proof.

## Standing

Proved; author-recorded at tier 0. An independent fresh-context
residue-verifier pass charged to refute it is described here as having left
all three clauses standing (3/3 not refuted, zero findings); no report, grade
or verification record of that pass is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record is
filed under `evidence/verify/`. On 2026-10-07 the statement's (K2') gloss
on L51 was corrected from "independently verified" to L51's recorded
standing, author-recorded at tier 0; the mathematics is unchanged. No Lean
declaration is planned for this claim. The statement's class
boundary is exact: one fixed modulus M, finitely many residue classes,
polynomial pieces of bounded degree, values factoring through Q_{>=0}.
Everything outside that boundary — non-integer growth exponents,
super-polynomial forms, unbounded 2-adic keying, lexicographic/ordinal targets,
non-factoring measures — is explicitly NOT covered and lives behind the
[[research/models_computation/polynomial_trajectory_impossibility_l90/doors/escape_the_trajectory_class/_index|escape_the_trajectory_class]]
door. The finiteness of the class system is load-bearing three times over
(finite degree multiset, finite leading-coefficient extrema, finitely many
classes at the endgame).

## Roadmap

- [x] Proved: no Q_{>=0}-valued termination measure has an eventually
  per-residue-polynomial encoding trajectory, for any degree and any
  modulus; K1' closes the polynomial-refinement ladder, K3' transfers
  the boundary to MS macro-step certificates.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the residue-verifier pass this card describes
  left none.
- [x] Evidence green in quick and full modes: chain families, the
  primitive-root flood, coprime-to-3 closure, the mirror sign datum,
  and mutation controls.
- [x] The adversarial program (existence attack at scale, independent
  re-derivation, definition-order probe, D' mirror falsifier, segment census) is
  walled —
  [[research/models_computation/polynomial_trajectory_impossibility_l90/doors/refute_the_impossibility/_index|refute_the_impossibility]].
- [ ] File the window-system stress grid claim-local (the d = 2 UNSAT systems
  with independently verified Farkas duals) —
  [[research/models_computation/polynomial_trajectory_impossibility_l90/doors/window_system_stress/_index|window_system_stress]]
  (dormant; the design exists and is described as executed adversarially,
  with no record of that execution retained).
- [ ] The residual gap outside the killed class —
  [[research/models_computation/polynomial_trajectory_impossibility_l90/doors/escape_the_trajectory_class/_index|escape_the_trajectory_class]]
  (dormant; no candidate is formulated to decision-ready shape).

**Next:**

1. Lift L51's util/lp harness from (lambda_r, c_r) to (a_r, b_r, c_r)
   and file the d = 2 grid as an evidence leg (window_system_stress).
2. Formulate the unbounded-2-adic-keying shape to decision-ready form —
   the door places it closest to the proof's own machinery.

## Research

Approaches and exploratory work concerning L90 are collected in
[[research/models_computation/polynomial_trajectory_impossibility_l90/_index|its research collection]].
