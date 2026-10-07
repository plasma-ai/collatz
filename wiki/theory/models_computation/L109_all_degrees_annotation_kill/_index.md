---
name: theory/models_computation/L109_all_degrees_annotation_kill
desc: |
  L109 (all-degrees annotation kill): no fixed-modulus per-residue
  POLYNOMIAL family — signatures (j, a_p, val(p)) mod M, forms in
  Q[x, y, z] of ANY degrees — represents the certificate annotation
  s: p -> s_p on dip words, nor N: p -> N_p, nor the pair, for the
  Terras rig and both cousin rigs (verbatim any odd m >= 3,
  b = +-1). Exponential-polynomial rigidity (Lemma E) collapses the
  coefficients triangularly; the two-row slope comparison kills the
  family. Self-contained; proved.
tags: []
sources: []
id: L109
statement: |
  Rigs T_{m,b} on Z_{>=1} (n even -> n/2; n odd -> (mn + b)/2) with
  (m, b) in {(3,1), (3,-1), (5,1)}; T_{3,1} is the shortcut map.
  Words p are parity prefixes (LSB-first), j = |p|, a_p the ones
  count, val(p) = sum w_i 2^{i-1}, d_p = 2^j - m^{a_p}; the prefix
  identity T^j(n) = (m^{a_p} n + rho_p)/2^j holds on the class
  {n == s_p (mod 2^j)} with s_p in [0, 2^j) the class
  representative; p is a DIP word iff d_p > 0; N_p is the least
  class element n >= 1 with n d_p > rho_p (equivalently
  T^j(n) < n). A FIXED-MODULUS POLYNOMIAL FAMILY is a pair
  (M, {L_r}) with M >= 1, r ranging over the signatures
  r(p) = (j mod M, a_p mod M, val(p) mod M), and each L_r(x, y, z)
  a polynomial over Q of any finite degrees; it REPRESENTS a
  function F on dip words iff F(p) = L_{r(p)}(j, a_p, val(p)) for
  every dip word p. THEOREM: for every rig (m, b) in
  {(3,1), (3,-1), (5,1)} — the proof works verbatim for every odd
  m >= 3, b = +-1 — (i) no fixed-modulus polynomial family
  represents s: p -> s_p on dip words; (ii) none represents
  N: p -> N_p; (iii) a fortiori none represents the pair
  p -> (s_p, N_p). For every family shape (M, degree bound d) the
  obstruction is witnessed by an explicit finite certificate: two
  q-rows times (T + 1) j-columns of two-ones words in a single
  signature cell and a single constant-k stratum, with
  T = (d + 1)^2 sufficient a priori. Outside scope: richer
  inputs (bit positions, 2-adic digit functionals, s_p itself),
  single-parameter subfamilies (exactly polynomial along a fixed-q
  column), s_p mod M admitted into the signature, and
  finite-modulus-KEYED limit representations (an incomparable
  class; open). [map: rigs T_{m,b}, word-side annotation of the
  descent-certificate layer]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:45:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/models_computation/L109_all_degrees_annotation_kill

[[theory/models_computation/_index|..]]

[[theory/models_computation/L109_all_degrees_annotation_kill/_proof|_proof]]: Proof of L109: the two-ones engine (prefix identity, class closed
form s = 2^{q-1} U(g), constant-k strata with the two-exponential
identity (*), t = 0 thresholds with N = s), Lemma E
(exponential-polynomial rigidity by Rolle induction), and the
certificate grid — co-cell columns force triangular coefficient
collapse, then the two-row slope comparison forces alpha = beta,
impossible on the chosen stratum. Self-contained.

[[theory/models_computation/L109_all_degrees_annotation_kill/evidence/_index|evidence/]]: Machine evidence for L109: 103 exact Fredholm infeasibility
certificates (3 rigs x 11 moduli x degrees 1-3, plus degree 4
on the Terras rig at four moduli) with every
engine fact asserted per witness, the closed form vs an
independent bit-lifting bijection on all two-ones words to
length 40, a prose-bound grid instance, verbatim-uniformity
probes on five rigs beyond the statement's three, the fixed-q
affine positive control, and four mutation legs. Exact
integer/Fraction arithmetic; quick ~0.2 s, full ~0.9 s.

***

**Significance.** The word-side polynomial flank of the type gate,
closed at all degrees. A descent-certificate rewrite rule carries
exactly the class-and-start data (s_p, N_p); a polynomial
representation of that annotation in the cheap word data
(j, a_p, val(p)), keyed on any fixed modulus, would be a polynomial
certificate annotation on the rewriting side. This claim kills that
description language outright: no degree, no modulus suffices — for
the Terras rig and for the cousin rigs alike, since a representation
kill is about the language, not about termination, so cousin-rig
death is the correct polarity under the sign gate
([[theory/models_computation/L42_cousin_kill_rig/_index|L42]]); the
machinery still sees the b = -1 asymmetry through the vacuous
thresholds (rho_p <= 0, N_p = s_p unconditionally) and the forced
k = m - 1 stratum. Together with the trajectory-side kill (claim
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]:
per-residue polynomial TRAJECTORY measures, n-indexed,
decrease semantics), the type gate is
polynomial-complete on both flanks: what remains against the gate
are non-polynomial escape modes, not bigger degrees.

**Mechanism.** The affine case dies by a six-word certificate: three
j-values kill the single exponential a linear form can carry, and a
second q-row forces a slope contradiction (the affine annotation
kill, in-area). At degree d the polynomial acquires val-powers — up
to d independent exponential scales 2^{w(j-1)} along a j-row — and
the three-point argument no longer closes. The lift here replaces it
with exponential-polynomial rigidity (Lemma E, a self-contained
Rolle induction proved in [_proof.md](_proof.md)): (d + 1)^2 + 1
co-cell columns force ALL polynomial coefficient functions to
collapse triangularly (every val-degree >= 2 annihilates, the
val-linear part is pinned to the stratum slope alpha), after which
the same two-row slope comparison forces alpha = beta, impossible on
the chosen stratum. The engine (two-ones class closed form,
constant-k strata, the two-exponential identity (*)) originates with
the affine kill; every engine fact is re-proved in full in
[_proof.md](_proof.md) and re-derived per witness by the evidence, so
the claim is checkable from this directory alone.

**Scope and honesty.** SELF-CONTAINED: the claim consumes neither the
denominator-realization claim
([[theory/models_computation/L108_denominator_realization/_index|L108]]) nor any
Pillai-type input; `depends_on` is empty. It does NOT discharge the keyed-limit
reading of the all-degrees defeat: finite-modulus-KEYED limit representations
(functions of the signature alone plus limit structure, no polynomial reading of
(j, a, val)) are an incomparable class, and their kill — specced as consuming
L108's lattice pumping — remains open at the
[[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]]
door. Single-parameter subfamilies CAN be exactly polynomial (the fixed-q column
has s = alpha val + (beta - alpha) 2^{q-1}, affine in val — witnessed in the
evidence); non-representability is a two-parameter phenomenon. Richer inputs are
outside the killed class — the identity (*) is itself such a form. The variant
admitting s_p mod M into the signature is NOT claimed (the
[[research/models_computation/all_degrees_annotation_kill_l109/doors/signature_enrichment/_index|signature_enrichment]]
door). The committed machine grid uses T = max((n_mono + 3)//2, d + 2) columns —
the Fredholm certificates are self-validating, so valid instances of the proof's
requirements suffice; the prose bound T = (d + 1)^2 is the a-priori sufficient
count, and the evidence re-runs one instance at the prose bound to show both
grids certify.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the annotation-kill flank this claim completes: with
the trajectory-side kill it makes the area's type gate
polynomial-complete on both sides of the certificate interface]].

**How to verify.** `python3 evidence/main.py` (full: about 0.9 s) or
`python3 evidence/main.py --quick` (about 0.2 s). The evidence
builds the certificate grid for all three rigs across eleven moduli
at degrees 1 to 3, plus degree 4 on the Terras rig at M in
{2, 3, 4, 8} (103 instances in full mode), asserts every
engine fact per witness (defining congruence, rho closed form, dip
positivity, identity (*), t = 0 bound, N_p = s_p by direct
recomputation, orbit simulation), finds and exactly verifies an
integer Fredholm vector per instance (y^T A = 0, y^T s != 0 — any
coefficient vector c with A c = s would give 0 != y^T s = 0),
cross-checks the class closed form against an independent
bit-lifting bijection on all two-ones words to length 40, probes the
verbatim clause on five rigs beyond the statement's three, and runs
four mutation legs. Exact integer/Fraction arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing fact — the
prefix identity, the two-ones engine, Lemma E, the grid construction — is proved
on the claim's own pages, and the machine evidence is green in quick and full
modes. Author-recorded at tier 0. An independent fresh-context verification
pass is described here as having rebuilt the Terras bijection, the prefix
identity, and the two-ones quantities
by its own bit-lifting construction (exhaustive j <= 10 on three rigs) and then
killed every shape (M, d) across seven rigs, M in {1, 2, 3, 4, 6, 12} and d in
{0, 1, 2, 3, 5} — d = 5 exceeding the evidence grid's maximum and rigs (7, +-1),
(9, +-1) probing the statement's verbatim any-odd-m clause — with its own
certificate family, independent of the committed Fredholm evidence: a
constant-signature two-ones column on which both s_p and the definition-direct
threshold N_p show nonvanishing (d+1)-st finite differences, 210/210 shapes
killed for both quantities. The difference functional is itself an exact
Fredholm dual (the signed binomials annihilate every monomial of x-degree <= d
and pay nonzero against the s-column, verified on all three statement rigs), so
the leg doubles as an independent re-verification of the committed certificate
family, which also reran green. A two-sided positive control confirmed the
statement's scope clause: fixed-q cell-respecting columns are exactly affine in
val on all four gap-parity strata (slopes 1/3 and 5/3, exact rationals) while a
stratum-crossing column is provably not affine — so the kill is not vacuously
strong. The review confirmed depends_on [] against the proof text: the engine
is fully self-carried. No report, grade or verification record of that pass is
retained in this repository, so it warrants no tier, and the claim stands as
author-recorded until a record is filed under `evidence/verify/`. On
2026-10-07 the statement's grid-size clause was corrected from
"T = (d + 1)^2 columns sufficient" to "T = (d + 1)^2 sufficient": the
grid has T + 1 columns (the proof's Step 0 and Witnesses, 2(T + 1) words).
An adversarial re-verification program (independent
certificate re-verification, engine re-derivation with uniformity probes on rigs
beyond the three, and an honest existence search for representing families) is
recorded at the
[[research/models_computation/all_degrees_annotation_kill_l109/doors/refute_the_kill/_index|refute_the_kill]]
door, walled by the exactness of the certificates. No Lean declaration exists
for this claim in this tree.

## Roadmap

- [x] Proved self-contained (every load-bearing fact on the claim's
  own pages, depends_on empty).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  by paths and date, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes (210/210 shapes killed by its own
  certificate family, positive control confirming the kill is not vacuously
  strong) left none.
- [x] Evidence green in quick and full modes: 103 exact Fredholm
  certificates across three rigs, verbatim-uniformity probes on rigs
  beyond the statement's three, four mutation legs.
- [x] Adversarial re-verification program walled at
  [[research/models_computation/all_degrees_annotation_kill_l109/doors/refute_the_kill/_index|refute_the_kill]]
  by the exactness of the certificates.
- [ ] Keyed-limit reading of the all-degrees defeat — an incomparable class, not
  discharged here, recipe on record:
  [[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]].
- [ ] Signature enrichment (s_p mod M in the key; richer inputs) — not claimed:
  [[research/models_computation/all_degrees_annotation_kill_l109/doors/signature_enrichment/_index|signature_enrichment]].

**Next:**

1. Execute the recorded recipe at
   [[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]]:
   pump one Parikh component along a compatible period (L108 (iii-b)/(iii-c))
   for unbounded d_p in one residue class mod M against rho on a strictly
   different exponential scale, with Lemma E supplying the scale step. L108's
   pumping fixes only d_p mod M, so keeping the pumped words in one signature
   cell (j mod M, a_p mod M, val(p) mod M) is a step the recipe still owes, and
   the (5, 1) rig needs an analog of L108 for 2^j - 5^a.
2. Open
   [[research/models_computation/all_degrees_annotation_kill_l109/doors/signature_enrichment/_index|signature_enrichment]]
   on its cheaper half: prove the D-periodicity of s mod M along the grid and
   re-run the argument on the refined co-cells.

## Research

Approaches and exploratory work concerning L109 are collected in
[[research/models_computation/all_degrees_annotation_kill_l109/_index|its research collection]].
