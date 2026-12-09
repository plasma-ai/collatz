---
name: theory/models_computation/L51_per_residue_affine_impossibility
desc: |
  L51 (per-residue affine impossibility): no termination measure
  for D on any step-closed set containing the encodings, with
  values in Q>=0, has an eventually per-residue-affine encoding
  trajectory t(n) = lambda_r n + c_r (n = r mod M) -- any modulus
  M, any rates, any constants. Kills every finite-modulus affine
  refinement at once and, composed with L41's Lemma N, the arctic
  and tropical classes. Proved; map: shortcut T via the L17 bridge;
  the L42 mirror instances run UNSAT likewise.
tags: []
sources: []
id: L51
statement: |
  Conventions: D, the encoding a^n, the shortcut map T, and the
  segment inventories (i)/(ii) are as in L17 (map: T computed
  natively by D via the L17 bridge). A termination measure for D on
  a step-closed set S containing every encoding is as in L41:
  mu: S -> (W, <) into a well-founded strict order with
  mu(step(w)) < mu(w) for every w in S with |w| >= 2; here
  W = Q_{>=0} with its usual order restricted to mu's image (any
  measure with rational values rescales into this form; N-valued
  measures are the special case); t(n) = mu(a^n) is the encoding
  trajectory. Call t eventually per-residue affine if there are a
  modulus M >= 1, a threshold N0, and for each residue r mod M a
  rate lambda_r in Q and a constant c_r in Q with
  t(n) = lambda_r n + c_r for all n >= N0 with n = r (mod M).
  Claim: no termination measure for D on any step-closed S
  containing all encodings, with values in Q_{>=0}, has an
  eventually per-residue-affine encoding trajectory -- for any
  modulus M, any rates, any constants. Corollaries: (K1) for all
  M, M' >= 1, no measure on the L18 canonical states of the form
  mu(shape(i, j)) = alpha + beta i + gamma j with nonnegative
  rational coefficients keyed on (shape, i mod M) or on
  (shape, i mod M, j mod M'), nor any refinement of the coefficient
  keys by finitely many residue classes, is a termination measure:
  on the encodings such a measure is per-residue affine with
  modulus lcm(M, M') exactly (threshold N0 = 1), so the claim
  applies -- every finite modulus at once. (K2) no arctic
  (max-plus) or tropical (min-plus) natural matrix interpretation
  is a termination measure: by L41's Lemma N its encoding
  trajectory is eventually per-residue affine with rates in
  Q_{>=0}, the shape the claim forbids.
status: proved
tier: 0
depends_on:
  - L17
  - L18
created: 2026-07-23T17:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/L51_per_residue_affine_impossibility

[[theory/models_computation/_index|..]]

[[theory/models_computation/L51_per_residue_affine_impossibility/_proof|_proof]]: Proof of L51 (per-residue affine impossibility): rates are
nonnegative and finitely many; the halving chain forces
infinitely many distinct trajectory values; chain families
n_i = 3^i 2^(K+1-i) m - 1 propagate the factor (3/2)^K and zero a
full arithmetic progression of classes; the zeros flood forward
through T-images onto every class whose 3-part component is a
power of 2 (using -1 in <2> mod 3^B); the 2^k chain lands there,
contradicting distinctness. Corollaries K1 and K2.

[[theory/models_computation/L51_per_residue_affine_impossibility/evidence/_index|evidence/]]: Machine checks for L51: chain-family and flood-group arithmetic
(the Step 3 and Step 4 objects, exactly as the proof uses them),
the corollary (K1) instance grid UNSAT with independently
verified Farkas duals on both D and the L42 mirror, and mutation
controls (a halving-only system is SAT with a verified witness;
a corrupted dual is rejected). Exact rational arithmetic,
deterministic; ~0.1 s --quick, ~2 s full.

***

## Significance

L41 forces the encoding trajectory of any termination measure to be
non-monotone and non-periodic; this claim closes the minimal
syntactic family those forcings leave open: trajectories affine in
n with coefficients keyed on finitely many residue classes. The
kill is uniform in the modulus -- one statement empties the whole
mod-M ladder, where the mod-2 instance had previously been decided by
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
exact cone computation and each further modulus would
otherwise have needed its own machine run. The mechanism is worth
stating: positive rates cannot survive the (3/2)^K amplification
along explicit odd chain families, the resulting zeros propagate
forward through T-images and backward through halving onto every
class whose 3-part is a power of 2, and the 2^k chain -- on which
strict descent forces infinitely many distinct values -- lands
exactly there. Composed with L41's Lemma N (every arctic or
tropical one-letter trajectory is eventually per-residue affine
with nonnegative rational rates), the same statement empties the
arctic and tropical classes; that composition is recorded as
(C4)/(C5) on L41.

The statement quantifies over the encoding TRAJECTORY shape, not
the measure-class syntax: any measure -- whatever its internal
structure -- whose encoding trajectory is eventually per-residue
affine is excluded. Surviving measures must have trajectories that
are genuinely nonlinear in n, or use keys of growing modulus, or
not factor through Q_{>=0} at all, or not be per-step measures on
configurations -- see the doors.

## How to verify

Re-derive Steps -1 through 5 on
[[theory/models_computation/L51_per_residue_affine_impossibility/_proof|_proof]]:
everything is elementary arithmetic -- affine forms under limits
inside fixed classes, images of arithmetic progressions
(m -> cm mod P realizes gcd(c, P) Z/P), and the cyclic unit group
(Z/3^B)* with its unique involution. The two load-bearing
bookkeeping points are the gcd computations in Steps 3-4 (the
bottoms realize -1 mod gcd(2 3^K, P) = 2 3^B; their T-images
realize -1 mod 3^B) and the closure (-1) <2> = <2> in (Z/3^B)*.
Check the corollary reductions: a (K1) measure restricted to the
encodings has j pinned to 0 and i = n, so it is per-residue affine
with threshold 1; (K2) is Lemma N's normal form on L41. Then run
`evidence/main.py` (~0.1 s --quick, ~2 s full): chain-family and
flood-group arithmetic exactly as the proof uses them, and the (K1)
instance grid -- moduli {1, 2, 3, 4, 6, 8, 12}, thresholds
N0 in {1, 65}, both D and the L42 mirror D' -- each instance UNSAT
with a Farkas dual found by exact rational simplex and re-verified
by an independent checker, plus mutation controls (a halving-only
system is SAT with an explicit verified witness; a corrupted dual
is rejected). The instances are corroboration: nothing in the proof
depends on them.

## Standing

Proved; author-recorded at tier 0. The proof is self-contained given
[[theory/models_computation/L17_tag_system_equivalence/_index|the L17
segment inventories -- its only proof-level dependency]];
[[theory/models_computation/L18_regular_over_approximation/_index|L18
supplies the canonical states the corollary (K1) cone is keyed
on]];
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41
supplies the termination-measure setting and the Lemma N normal
form that (K2) cross-references (the combined arctic/tropical kill
is owned as (C4)/(C5) on L41, which depends on L51, so L41 is not
listed in L51's `depends_on` to keep the dependency graph acyclic)]]. This card
describes an independent fresh-context verification pass -- its
exact-rational simplex and Farkas machinery frozen before author
contact and its UNSAT verdicts certified by a standalone checker --
that decided the
trajectory-level LP UNSAT with verified Farkas duals on 54
instances -- M in {1, 2, 3, 4, 5, 6, 8, 12, 24} with 5 and 24
beyond the committed grid, N0 in {1, 33, 65}, both D and the L42
mirror D' -- decided the K1 cone over L18's canonical states UNSAT
across three residue-keying conventions (instances of the
any-refinement clause), ran mutation controls in both directions
(halving-only system correctly SAT with witness t(n) = n; a
planted survivor found when the S3 families are dropped; a
corrupted dual rejected), re-derived _proof.md's chain family,
AP-image facts, and flood closure by machine, and adjudicated the
L51/L41 dependency pair acyclic at lemma granularity on the proof
texts -- the core theorem consumes only L17 segment facts and
step-closure; L41's Lemma N is self-contained. No report, grade or
verification record of that pass is retained in this repository, so
it warrants no tier, and the claim stands as author-recorded until a
record is filed under `evidence/verify/`. No Lean declaration is
planned on this row.

Scope boundaries, stated exactly. Values in Q_{>=0} is a
normalization, not a loss, for measures whose values embed in an
ordered subfield of Q; measures into abstract well-founded targets
with non-numeric values (lexicographic pairs, ordinal values) are
NOT covered unless their trajectory factors through such a form --
they are live candidates, not survivors of this claim. Per-step is
part of the boundary: measures not defined per-step on
configurations (macro-step or amortized schemes over T-segments)
are outside the statement. The polynomial lift of this claim --
per-residue POLYNOMIAL trajectories of any degree, any modulus --
is
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]],
which subsumes this statement as its degree-1 case; this
page stands as the self-contained d = 1 instance, and it is what
L41 (C4)/(C5) consume.

Sign-honesty. The +1 of the map enters the proof exactly once, in
Step 3's chain family (n = -1 mod 2^(K+1)); for the 3n-1 mirror
system D' of L42 the growth chains sit at n = +1 mod 2^(K+1) and
the conclusion transfers with that single substitution, consistent
with D' having immortal encoding orbits (L42) and hence no
termination measure at all. The evidence grid runs both systems.

Machine corroboration context. The Farkas dual supports in the
instance grid concentrate on decrease rows along the odd chains --
the machine shadow of Steps 2-3. A localization datum from the
wider program: first-return windows over a single 5-step parity
word family (the 105-mod-128 windows studied around L28) already
exercise dual-support row variants sufficient for the UNSAT in
every decided mode, so the obstruction is local to a thin slice of
the constraint system.

The registry statement of record and the proof page agree on this
claim's scoping; the statement above restates them with the
setting (termination measure, step-closed S, trajectory,
eventually-affine form) folded in rather than cited.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate kill ladder this claim rungs: the
uniform affine kill between L41's trajectory forcing and L90's
all-degrees lift]].

## Roadmap

- [x] Proved: no Q_{>=0}-valued termination measure for D has an
  eventually per-residue-affine encoding trajectory, for any modulus,
  rates, or constants; corollaries K1 (every finite-modulus affine
  refinement) and K2 (arctic and tropical classes, via L41's Lemma N).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject's
  paths and date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The two-prong refutation program ran to completion and failed --
  [[research/models_computation/per_residue_affine_impossibility_l51/doors/refute_the_impossibility/_index|refute_the_impossibility]]
  (walled by the proof).
- [x] The polynomial lift is filed: L90 subsumes this claim as its
  degree-1 case; this page stands as the self-contained d = 1 instance
  that L41 (C4)/(C5) consume.
- [ ] The uncovered certificate shapes --
  [[research/models_computation/per_residue_affine_impossibility_l51/doors/escape_the_trajectory_class/_index|escape_the_trajectory_class]]
  (open): non-polynomial magnitude, growing-modulus keys, non-numeric
  well-founded targets, non-per-step schemes.

**Next:**

1. Formulate one escape-route shape to a decidable form, running it
   first through the D' mirror filter (any shape that would apply
   verbatim to D' is refuted before it starts).
2. For non-per-step schemes, probe whether weak interior rows admit a
   certificate for some non-polynomial boundary trajectory -- L90's
   (K3') already closes every eventually per-residue-polynomial
   boundary trajectory in the macro-step class MS, and the door names
   the non-polynomial case as the genuinely open sub-question.

## Research

Approaches and exploratory work concerning L51 are collected in
[[research/models_computation/per_residue_affine_impossibility_l51/_index|its research collection]].
