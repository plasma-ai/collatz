---
name: theory/models_computation/L137_macro_step_cone
desc: |
  L137 (macro-step cone): the MS certificate class restricted to
  per-shape affine measures keyed mod M on the a-count and/or mod M'
  on the pair-count is captured EXACTLY by a finite rational cone
  system (satisfiable over Q iff the class is nonempty), and the
  decision over the seeded 16-mode x 2-system grid is UNSAT in
  every cell: 30 cells by on-disk Farkas dual, the j%16 pair by
  theorem (L139 Corollary S via L138 on D, L138's D' corollary on
  D'). Macro-stepping does not rescue affine or modulus-keyed
  measures. Map: shortcut T.
tags: []
sources: []
id: L137
statement: |
  Fix De Mol's 2-tag system D (productions a -> bc, b -> a,
  c -> aaa; encoding E(n) = a^n) and the 3n-1 rig D' (productions
  a -> cb, b -> a, c -> aaa; encoding E(n) = a^(n-1)), each with its
  invariant language R and canonical states (S, i, j) — S among the
  three shapes S1, S2, S3, i the a-count, j the pair-count — and
  the seven stepping sub-rows T1-T7 with weak rows T1, T2, T3, T4,
  T6 and strict rows T5, T7, all as named on L138. For moduli
  M >= 1 and M' >= 1, MS-Aff(M, M') is the set of maps
  Phi(S, i, j) = alpha[S, i mod M, j mod M'] +
  beta[S, i mod M, j mod M'] * i + gamma[S, i mod M, j mod M'] * j
  with rational coefficients (a key residue is dropped when its
  modulus is 1) such that (V) Phi >= 0 on every canonical state,
  (W) Phi(pre) >= Phi(post) at every application of a weak row, and
  (S) Phi(pre) > Phi(post) at every application of a strict row.
  Members are genuine macro-step certificates (their image lies in
  (1/N) Z_{>=0}, well-founded), and any per-shape-affine keyed MS
  certificate, with the standard order on Q-values, normalizes
  into the class. EXACTNESS: the finite
  linear system over Q generated per (sub-)row — decrease
  coefficients nonnegative on each exactly-split residue sub-cone,
  corner margin 1 at strict rows and 0 at weak rows, all
  coefficients nonnegative — is satisfiable over Q if and only if
  MS-Aff(M, M') is nonempty. DECISION (the grid): for every mode in
  {affine} U {i%M : M in {2,3,4,6,8,12,16}} U
  {j%M' : M' in {2,3,4,6,8,12,16}} U {(i%2, j%2)} and both systems
  D and D', MS-Aff(M, M') is EMPTY. Thirty of the thirty-two cells
  are decided unconditionally by exact rational LP with an on-disk
  verified Farkas dual each; the two j%16 cells are decided by
  theorem: on D the boundary trajectory of any MS-Aff member is
  per-residue affine, hence cannot strictly descend along the
  shortcut map T (L139 Corollary S through L138's localization),
  and on D' the MS class is empty outright (L138's D' corollary) —
  no direct LP dual for that pair is among the committed
  certificates. The minimal affine
  cores are the odd-segment growth loop T1/T3/T6/T7 on D and the
  even-branch loop T2/T5 on D', each with a hand-checkable
  infeasibility chain. [map: shortcut T]
status: proved
tier: 0
depends_on: [L17, L18, L138, L139]
created: 2026-07-23T17:52:00Z
updated: 2026-10-07T22:42:05Z
---

# theory/models_computation/L137_macro_step_cone

[[theory/models_computation/_index|..]]

[[theory/models_computation/L137_macro_step_cone/_proof|_proof]]: Proof of L137 (macro-step cone): membership and the (V)
normalization, the MS canonicity normalization re-derived for the
weak/strict row split (N1-N4), the exact sub-cone encoding and
the exactness claim (LP satisfiable over Q iff MS-Aff(M, M')
nonempty), the grid decision (30 cells by Farkas dual, the j%16
pair by theorem), the two hand-checkable minimal cores, and the
post-mortem: why the weak relaxation buys nothing for affine
geometry.

[[theory/models_computation/L137_macro_step_cone/evidence/_index|evidence/]]: Machine evidence for L137: word-level table validation for both
systems, the 30-certificate inventory (j%16 pair absent by
design), Farkas-dual verification with provenance against the
regenerated cone systems, the two hand-core infeasibility chains
as explicit dual combinations, and mutation probes. Exact
Fraction arithmetic, simplex-free; quick ~0.2 s, full ~1 s.

***

**Significance.** L138 shows the macro-step interior is free for
certificate EXISTENCE; this claim decides what happens when the
interior is not free but syntactically pinned: per-shape affine
measures with coefficients keyed on residues of the state
parameters. These are the natural machine-searchable certificate
families — the per-step versions were killed earlier in the
tag-system layer, and the question here is whether the weak/strict
margin split (the only delta from the per-step systems) unwelds any
of those kills. The answer is no, in the strongest available form:
a finite exact cone system captures each class exactly, and every
seeded grid cell is empty, with a standalone Farkas certificate for
30 of 32 cells. The post-mortem identifies why: the kill is the
affine geometry of the growth loops — on D the odd-segment loop
(one pair pays for three a's at T6, capped returns at T1/T3, one
margin-1 payment at T7), on D' the mirrored even-branch loop — and
weakening interior margins from 1 to 0 only removes lower-order
constants from the infeasibility chains. Modulus keys of any grid
size tile the same loop through their residue banks. What the
macro-step relaxation buys is invisible to per-residue-affine data,
which is exactly where
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
relocates the boundary question and where
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]] closes
it for these shapes.

**Conventions.** Canonical states, parses, and the invariant
language are those of
[[theory/models_computation/L18_regular_over_approximation/_index|L18]];
the tag-system-to-Collatz dictionary is
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]'s; the
T1-T7 sub-row naming and the weak/strict split are pinned on
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]].
The map convention is the shortcut map T throughout. State
parameters are written (S, i, j) with i the a-count and j the
pair-count for all three shapes. The D' tables are used through
their definition and re-validated against word-level simulation by
this claim's own evidence.

**Scope.** Decided here: exactly MS-Aff(M, M') for the sixteen grid
modes on both systems — macro-step certificates whose interior
syntax is per-shape affine with finite-modulus keys. Not decided
here: MS certificates with non-affine interiors but
per-residue-affine boundary trajectories (that strictly larger
family also dies, by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
localization plus
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S — the route the D-side j%16 cell's by-theorem decision
instantiates); and the non-affine boundary shape families, which
are decided on
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]
and
[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]].
All-moduli impossibility for the state-affine MS family (every M,
M', beyond the grid) follows from the same localization route; the
grid cells are the unconditional certificate-backed instances. The
greedy minimal cores are minimal with respect to deletion, not
guaranteed minimum-cardinality, and are stated relative to
coefficient nonnegativity.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the macro-step lane this claim decides: affine and
modulus-keyed MS measures captured exactly by a cone and emptied
across the seeded grid]].

**How to verify.** Read [_proof.md](_proof.md) for the normalization,
the exactness argument, and the hand-checkable core chains. Machine
evidence: `python3 evidence/main.py` (full: about 1 s) verifies
word-level table validation for both systems, the 30-certificate
inventory (the j%16 pair absent by design), every Farkas dual with
provenance against the regenerated systems, the two hand cores as
explicit dual combinations, and three mutation probes;
`--quick` (about 0.2 s) verifies the fast-class certificates. The
certificates in `evidence/assets/certs/` were produced by the
documented full-grid search run (exact rational simplex, Bland's
rule; the run and its wall time are recorded in
[_proof.md](_proof.md)); verification is simplex-free and
self-contained.

**Standing.** Proved (see [_proof.md](_proof.md)): the exactness claim is prose,
the grid decision is machine-checked with committed certificates for thirty
cells, the j%16 pair decided by theorem.
Author-recorded (tier 0): the retained verification material is a reviewer
harness, kept verbatim under `evidence/verify/` as a frozen verify leg — the
reviewer's own MS-Aff encoder, its exact Fraction simplex with Farkas checker,
and direct LP duals for both j%16 cells, driven by the wrapper `run.py` — with
a provenance note but no report, grade or subject revision, so it confers no
tier. This card describes the fresh-context refutation review that produced
it: the review re-ran the full 32-cell grid with its own encoder, exact
Fraction simplex, and Farkas checker (all frozen before author contact) — every
cell UNSAT with self-verified duals, including direct LP duals for both j%16
cells; cross-validated the encoders (row multisets identical up to positive
scaling on all thirty committed cells), verified all thirty on-disk author
duals under its independent checker, re-derived the hand cores exactly,
extracted the state tables by raw simulation on a 40x40 box, pressed the
exactness and normalization clauses with planted-SAT and corrupted-dual
controls in both directions, and ran an original 18-cell off-grid parameter
extension (moduli coprime to the seeded set, both systems) — all UNSAT with
verified duals. Of that review only the j%16 duals and engine are retained, as
the leg re-run at the ceremonies that touch this claim (see the
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door for what remains open there); no record of the review (revision, scope,
verdict, grade) is retained. The registry dependency record for this claim
named L17 and L18 only; the statement of record here additionally carries L138
and L139 in `depends_on` because the j%16 pair of grid cells is decided through
L139 Corollary S via L138's localization (D) and L138's D' corollary
(D') — the thirty LP-decided cells stand on their Farkas duals alone and
need neither. A grid-completeness incident in this claim's history (a 32-of-32 count once claimed while the true certificate count
was 30) is preserved honestly at the
[[research/models_computation/macro_step_cone_l137/doors/grid_count_honesty/_index|grid_count_honesty]]
door; the open statement-level recount of the grid as 32 certificate-backed
cells (the direct LP duals for the j%16 pair being retained) is the
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door; the refutation surface (independent encoder, independent simplex,
independent table re-derivation) is recorded at the
[[research/models_computation/macro_step_cone_l137/doors/refute_the_cone/_index|refute_the_cone]]
door. On 2026-10-07 the statement's j%16 citation was corrected to name L138's
D' corollary for the D' cell, as [_proof.md](_proof.md) decides it, and its
gloss "no direct LP dual is on disk" to "none among the committed
certificates", since the reviewer's direct duals are retained under
`evidence/verify/`. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved: exactness of the cone capture, and every seeded grid
  cell empty — 30 cells by on-disk Farkas dual, the j%16 pair by
  theorem (L139 Corollary S via L138 on D, L138's D' corollary on
  D'); author-recorded at tier 0
  (the fresh-context review described in Standing — own encoder
  and exact simplex, all 32 cells UNSAT plus an 18-cell off-grid
  extension — left no retained report or grade).
- [x] Evidence green in both modes; the verifying j%16 duals and the
  review engine preserved under `evidence/verify/` as a frozen
  verify leg (re-run at the ceremonies that touch this claim).
- [x] Grid-count incident preserved and procedurally walled at
  [[research/models_computation/macro_step_cone_l137/doors/grid_count_honesty/_index|grid_count_honesty]]
  (the inventory check enforces the count).
- [x] Refutation surface recorded at
  [[research/models_computation/macro_step_cone_l137/doors/refute_the_cone/_index|refute_the_cone]].
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision,
  paths and verdict, graded by a separate grader, with the dependencies L17,
  L18, L138 and L139 reading tier at least 1 at filing (all four read tier 0
  in the live ledger). The reviewer harness retained there is a leg, not a
  report.
- [ ] The statement-level recount of the grid as 32 certificate-backed cells —
  the pair's decision of record stays by-theorem until a fresh verdict:
  [[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]].

**Next:**

1. Close
   [[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]:
   amend the statement to the 32-certificate-backed reading (the verifying duals
   already live in this tree) and take the amended statement through a fresh
   verification verdict.

## Research

Approaches and exploratory work concerning L137 are collected in
[[research/models_computation/macro_step_cone_l137/_index|its research collection]].
