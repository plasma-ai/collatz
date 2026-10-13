---
name: theory/models_computation/L127_affine_annotation_kill
desc: |
  L127 (affine annotation kill): for every rig (m odd >= 3,
  b = +-1) the certificate annotation map p -> (s_p, N_p) admits
  no fixed-modulus affine-family representation in the word data
  (j, a_p, val(p)) — witnessed by an explicit six-word certificate
  per modulus on two-ones classes, whose class closed form is a
  linear form in two independent exponentials. Single-parameter
  subfamilies can be affine; richer inputs are out of scope.
  Proved; map: certificate words over cousin rigs (annotation
  layer).
tags: []
sources: []
id: L127
statement: |
  Fix a rig (m, b): m >= 3 odd, b = +-1, under the shortcut map
  T_{m,b}(n) = n/2 for even n, (m n + b)/2 for odd n (the machine
  evidence exercises (3, +1), (3, -1), (5, +1) and, in full mode,
  (5, -1), (7, +1), (9, +1); the proof is verbatim for every odd
  m >= 3, b = +-1). Words are parity prefixes over {0, 1},
  LSB-first, 1 = odd step; for a word p: j = |p|, a_p = #ones,
  val(p) = sum_i w_i 2^{i-1}, d_p = 2^j - m^{a_p}, and rho_p the
  signed prefix remainder (rho_0 = 0; letter 0 leaves rho fixed;
  letter 1 at position i sends rho to m rho + b 2^{i-1}), so that
  T^j(n) = (m^{a_p} n + rho_p)/2^j on the class of p; s_p in
  [0, 2^j) is the unique residue mod 2^j whose orbit realizes p
  (the Terras bijection). p is a dip word iff d_p > 0; on its
  class, T^j(n) < n holds iff n d_p > rho_p, and N_p is the least
  class element n >= 1 with n d_p > rho_p. The ANNOTATION MAP of
  the certificate layer is p -> (s_p, N_p). A fixed-modulus affine
  family is a pair (M, {L_r}): M >= 1, signatures r(p) = (j mod M,
  a_p mod M, val(p) mod M), each L_r an affine form over Q in
  three variables; it REPRESENTS a function F on dip words iff
  F(p) = L_{r(p)}(j, a_p, val(p)) for every dip word p. THEOREM:
  no fixed-modulus affine family represents s: p -> s_p on dip
  words; none represents N: p -> N_p; a fortiori none represents
  the pair map. The obstruction is an explicit six-word
  certificate for every modulus M, on two-ones classes: the word
  W(q, j) (ones exactly at positions q < j, gap g = j - q) has
  class s = 2^{q-1} U(g) with U(g) = (m^{-1} mod 2^{g+1})
  (2^g - b) mod 2^{g+1}; on each constant-k stratum
  (k = k(g) in [0, m) periodic in g), m s = (1 + 2k) 2^{j-1}
  - b 2^{q-1} — a linear form in the two independent exponentials
  2^{j-1} and 2^{q-1} with distinct rational slopes (1 + 2k)/m and
  -b/m (distinctness needs 1 + 2k != -b: at b = -1 the k = 0
  stratum is degenerate — the slopes coincide and s = val/m is
  exactly affine there, so the kill lives on the strata with
  1 + 2k != -b), while val(W(q, j)) = 2^{q-1} + 2^{j-1} is their
  sum; and
  N = s on all six witnesses. Scope: the inputs are exactly the
  numeric word statistics (j, a_p, val(p)) — forms reading bit
  positions, 2-adic digit functionals, or s_p itself are out of
  scope and CAN represent the witnesses; single-parameter
  subfamilies CAN be exactly affine (the kill is a two-parameter
  phenomenon); at b = -1 the threshold layer is trivial
  (rho_p <= 0, so N_p = s_p for s_p != 0 — a sign-seeing datum:
  thresholds are a b = +1 phenomenon). [map: certificate words
  over cousin rigs T_{m, b} (annotation layer)]
status: proved
tier: 0
depends_on:
  - L108
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T20:12:25Z
---

# theory/models_computation/L127_affine_annotation_kill

[[theory/models_computation/_index|..]]

[[theory/models_computation/L127_affine_annotation_kill/_proof|_proof]]: Proof of L127 (affine annotation kill): the threshold formula and
the b = -1 trivialization, the two-ones closed form
s = 2^{q-1} U(g) and its constant-k strata (a linear form in two
independent exponentials), the six-word certificate defeating
every fixed-modulus affine family by a second-difference
argument, the extension from s to N via the t = 0 bound, and the
standing assessments: the TYPE gate and the composite leg-(iii)
status with its three binding consumption caveats.

[[theory/models_computation/L127_affine_annotation_kill/evidence/_index|evidence/]]: Machine evidence for L127: the closed form against the
bit-lifting bijection and direct orbit realization, thresholds
by orbit simulation with minimality, the six-word certificates
with exact infeasibility over Q and the 2x2-subgrid honesty leg,
the mod-4 census for N to level 16, the affine single-parameter
exhibits, and mutation legs. Exact arithmetic; quick ~0.2 s,
full ~2.2 s.

***

**Significance.** The annotation half of the automatic
certificate-family program. A descent-certificate family must carry,
for each certificate word p, its class s_p and its threshold N_p —
the two annotation components named in
[[theory/models_computation/L91_certificate_validity_decidable/_index|L91]]
as definitional requirements of an automatic family (L91 settles the
validity layer; this claim settles the annotation layer against
affine descriptions). The natural cheap description — per-residue
affine forms in the standard word statistics (length, weight, value)
— is killed exactly: the two-ones plane carries two independent
exponential scales with distinct slopes, and an affine form in
inputs whose only exponential content is the SUM of the two scales
cannot see them separately. Six points per modulus make that exact.
Together with the non-regularity of the coding relation
([[theory/models_computation/L69_terras_coding_nonregular/_index|L69]] —
independent: neither claim implies the other, since regular
relations need not be affine graphs and affine maps need not be
synchronized-regular), the two natural cheap descriptions of the
annotation layer are both walled.

**Conventions.** Certificate words are parity words of the cousin
rigs T_{m, b}, LSB-first, 1 = odd step. The class s_p is the Terras
bijection representative in [0, 2^j) (the encoding bridge of
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]
clause (iii)); the prefix identity T^j(n) = (m^{a_p} n + rho_p)/2^j
with the signed remainder convention is re-derived in _proof.md
sec. 1. Unlike the validity layer (b-blind), the annotation layer
SEES the sign of b: rho_p and N_p depend on b, and at b = -1 the
thresholds trivialize.

**Scope.** The killed class is per-residue affine forms in exactly
(j, a_p, val(p)). Three binding honesty caveats. (1) Richer inputs
are out of scope: forms reading the bit positions (q itself), 2-adic
digit functionals, or s_p as an input can represent the witnesses —
indeed the two-exponential identity itself is such a form. (2)
Single-parameter subfamilies can be exactly affine: the class-1
spine has N = 3 val + 2 at even length and 2 N = 3 val + 3 at odd
length, and each fixed-q two-ones column is affine in 2^{j-1};
non-affinity is a TWO-parameter phenomenon, and any honest reading
quotes the lemma with this caveat. (3) The three-j geometric leg is
load-bearing: every 2x2 subgrid of every committed certificate IS
affinely feasible — only the third j-value closes the system.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the annotation-kill flank this claim bases: the
affine case whose engine the all-degrees kill lifts]].

**How to verify.** `python3 evidence/main.py` (full: about 2.2 s) or
`python3 evidence/main.py --quick` (about 0.2 s). The evidence
checks the closed form against the independent bit-lifting bijection
AND direct orbit realization; verifies thresholds by direct orbit
simulation with minimality, the b = -1 trivialization, and the t = 0
bound; constructs the six-word certificate for every modulus M in
{2, 3, 4, 8} (quick) or {2, 3, 4, 5, 6, 8, 9, 12, 16, 24, 30}
(full) on all rigs, asserts every side condition per witness, and
proves each six-point system exactly infeasible by Gaussian
elimination over Q while every 2x2 subgrid stays feasible; runs the
population census (all realized signature cells mod 4 over the full
dip-word population to level 16 at rig (3, +1) — 64 cells — are
already infeasible for N); exhibits the affine single-parameter
subfamilies and the t = 1 rebounds; and runs mutation legs (a
synthetic affine map is accepted by the same checker; corrupted
class and threshold values are caught by the independent
cross-checks). Exact integer and Fraction arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the lemma's proof
is self-contained given the prefix identity and the Terras bijection
(both re-derived or cited in-page): sections 1-3 of the proof use no
sibling claim. The TYPE gate and the composite leg-(iii) status
(which consumes
[[theory/models_computation/L108_denominator_realization/_index|L108]]
under three binding caveats — the only content
behind this page's depends_on) are standing assessments recorded in
_proof.md secs. 5-6; the lemma itself never uses L108. On 2026-10-07
sec. 6 was corrected to scope the L108-closed composite to the m = 3
rigs, the only step data L108 treats, and to cite L108's clauses by
their own labels. Machine evidence green in quick and full modes.
Author-recorded at tier 0.
An independent fresh-context verification pass, frozen before any
author surface was read, is described here as having rebuilt the
base layer from scratch (its
own Terras bijection with CRT lifting, prefix identity and rho
recursion, two-ones closed form and stratum identity to j <= 13,
thresholds by exact inequality) and ran its own bucket search over
two-ones dip words with exact affine-fit infeasibility over Q —
left-nullspace certificates verified by a standalone checker —
finding an infeasible signature class for BOTH s and N at every
modulus in {2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 16, 24, 30, 32} (three
beyond the committed grid) across eight rigs including (7, -1) and
(11, +1); its census reproduced the 64 infeasible mod-4 signature
cells, replicated the committed-shape honesty exhibit (the third j
is load-bearing), caught all planted mutations, and confirmed the
b = -1 degenerate-stratum boundary recorded in the statement —
its first heavy pools landed all-degenerate strata and correctly
found no certificate until both g parities were probed, the
distinct-slopes clause doing real work. The dependency audit
confirmed sections 1-4 clean of L108. No report, grade or
verification record of that pass is retained in this repository, so
it warrants no tier, and the claim stands as author-recorded until a
record is filed under `evidence/verify/`. No Lean declaration is
planned for this claim.

## Roadmap

- [x] Proved for every rig (m odd >= 3, b = +-1), self-contained in
  sections 1-4.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes (the base layer rebuilt from
  scratch, certificates at three moduli beyond the committed grid across eight
  rigs, the b = -1 degenerate-stratum boundary surfaced) left none.
- [x] Evidence green in quick and full modes: exact infeasibility
  per modulus with the 2x2-subgrid honesty leg, the mod-4 census to
  level 16, and mutation legs.
- [x] Refutation program walled at
  [[research/models_computation/affine_annotation_kill_l127/doors/refute_the_affine_kill/_index|refute_the_affine_kill]]
  (the wall is the second-difference argument itself).
- [ ] The one-bit residual: is t = [N > s] representable per residue class of
  the word data?
  [[research/models_computation/affine_annotation_kill_l127/doors/boolean_threshold_representability/_index|boolean_threshold_representability]].
- [ ] The all-degrees / keyed-limit defeat of p -> N_p consuming the L108 engine
  under this page's three binding caveats:
  [[research/models_computation/affine_annotation_kill_l127/doors/all_degrees_defeat/_index|all_degrees_defeat]]
  (the formula-reading kill stands as L109, owned elsewhere).
- [ ] An elementary in-tree replacement for the global level-set form, where
  Pillai still bites — recorded at the superseded
  [[research/models_computation/affine_annotation_kill_l127/doors/pillai_conditional/_index|pillai_conditional]]
  door.

**Next:**

1. Decide
   [[research/models_computation/affine_annotation_kill_l127/doors/boolean_threshold_representability/_index|boolean_threshold_representability]]:
   either direction sharpens the annotation wall, and the door already
   inventories the structured families (class-1 spine, off-spine rebounds, the
   cofinal t = 0 family) a resolution must respect.
2. Execute the first move recorded at
   [[research/models_computation/affine_annotation_kill_l127/doors/all_degrees_defeat/_index|all_degrees_defeat]]:
   pump one compatible period for same-class unbounded d_p and play rho's
   strictly different exponential scale against any mod-M key.
3. Replace the external Pillai input on the global level-set form with
   elementary in-tree arithmetic, starting from the fixed-weight fragment
   already in hand
   ([[research/models_computation/affine_annotation_kill_l127/doors/pillai_conditional/_index|pillai_conditional]];
   for the log2-3 rigs the door records the effective, non-elementary
   discharge through
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's measure]] — the
   elementary form and the other odd m remain the open part).

## Research

Approaches and exploratory work concerning L127 are collected in
[[research/models_computation/affine_annotation_kill_l127/_index|its research collection]].
