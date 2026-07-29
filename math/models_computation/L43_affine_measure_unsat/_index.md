---
name: models_computation/L43_affine_measure_unsat
desc: |
  L43 (affine measure UNSAT): mod-2-refined per-shape affine
  measures (alpha, beta, gamma coefficient banks keyed on the
  a-count parity, per shape of De Mol's D) contain no R-relative
  termination certificate: the exact linear system (44 constraints
  / 18 vars) is UNSAT over Q, with a 7-constraint minimal core
  whose infeasibility is checkable by hand. The c-phase flips
  a-count parity every step, welding both parity banks. Proved;
  map: 3n+1 shortcut T on a^n.
tags: []
sources: []
id: L43
statement: |
  Let D = {a -> bc, b -> a, c -> aaa} be De Mol's 2-tag system
  computing the 3n+1 shortcut T on the unary encoding a^n (tag
  conventions as in L17), and let R be the regular invariant of L18
  with canonical states S1(i,j) = a^i (bc)^j, S2(j,i) = (bc)^j a^i,
  S3(j,i) = c (bc)^j a^i (i the a-count, j the bc-pair count). A
  mod-2-refined affine measure assigns mu(S, i, j) =
  alpha[S, i mod 2] + beta[S, i mod 2] i + gamma[S, i mod 2] j
  with rational coefficients, bounded below on
  the states of R and strictly decreasing with a uniform margin
  eps > 0 at every tag step within R; the plain affine class is the
  parity-blind sub-case. THEOREM: (i) the plain affine class
  contains no such termination certificate for D on R (20-constraint
  exact system over 9 coefficient variables, UNSAT over Q); (ii) the
  mod-2-refined class contains none either (44 constraints over 18
  variables, UNSAT over Q), with a 7-constraint minimal infeasible
  core — T1[i odd] corner, T3 v-slope, T6[i even] corner, u-slope,
  and v-slope, T6[i odd] corner, T7[i odd] u-slope — whose
  infeasibility over the nonnegative-coefficient cone is checkable
  by hand; (iii) the soundness gate: the same decision procedure on
  the 3n-1 rig D' of L42 returns UNSAT for both classes, as required
  by D''s immortal encoding orbit, and D''s plain-affine minimal
  core is {T2' corner, T5' corner} — a different infeasibility
  geometry from D's, which lies on the odd-segment growth path.
  Canonicity: shifting and scaling puts any certificate of the class
  into the normal form values >= 0, margin 1, and boundedness below
  under unbounded i and j forces all coefficients >= 0, so the
  decided nonnegative-coefficient cone exhausts the class. The
  margin-eps normalization EXCLUDES measures with non-uniform
  positive decrease into a general well-founded order; those are not
  affine-class certificates in this sense and remain outside the
  statement. [map: 3n+1 shortcut T on a^n; D' side per L42's 3n-1
  shortcut T']
status: proved
tier: 1
depends_on: [L18, L42]
created: 2026-07-23T18:20:00Z
updated: 2026-07-23T18:10:50Z
---

# models_computation/L43_affine_measure_unsat

[[models_computation/_index|..]]

[[models_computation/L43_affine_measure_unsat/_proof|_proof]]: Proof of L43: the
canonicity normal form (nonnegative-coefficient cone, margin 1), the exact cone
encoding of universal decrease into a finite linear system over Q, the machine
UNSAT decisions for the plain and mod-2-refined classes with verified Farkas
duals, the hand-checkable infeasibility chain of the 7-constraint core, the
parity-welding post-mortem, and the D' soundness gate with its contrasting core.

[[models_computation/L43_affine_measure_unsat/doors/_index|doors/]]: Doors of
L43: the walled adversarial program against the UNSAT verdicts (existence
attack, independent Farkas duals, core minimality, the D' core contrast, and the
demotion-grade label-translation catch kept falsifiable), the dormant non-affine
certificate frontier (growth terms, matrix products, lexicographic orders, and
the weak-decrease variant behind the margin normalization), and the dormant
failure-geometry diagnostic (core location as a sign-seeing instrument across
the rig family).

[[models_computation/L43_affine_measure_unsat/evidence/_index|evidence/]]:
Machine evidence for L43: both tables validated against raw word simulators,
plain (20/9) and mod-2 (44/18) systems decided UNSAT for D and D' by exact
simplex with independently verified Farkas duals, the pinned 7-core with
per-deletion SAT witnesses and full-mode re-derivation, the mistranslated-core
SAT witness, the D' plain core {T2' corner, T5' corner} with minimality, and two
mutation probes. Exact Fraction arithmetic; quick ~0.13 s, full ~0.22 s.

***

**Significance.** The first certificate family killed outside the
monotone/periodic reach of trajectory-forcing arguments. Members of
the mod-2-refined class can be non-monotone and non-periodic on
encodings, so the kill of
[[models_computation/L41_trajectory_forcing_kill/_index|L41]] does
not touch them; this page decides them by exact computation instead,
and its plain-affine leg (i) independently re-derives what L41
forces, cross-validating theorem and harness. The post-mortem
explains WHY the refinement buys nothing: the growth phase T6 adds 3
to the a-count at every step, flipping its parity and welding the
two coefficient banks into one under-determined chain that must pay
for the 3x growth — parity of the a-count is not a stable feature
along the c-phase. That mechanism is not special to mod 2:
[[models_computation/L51_per_residue_affine_impossibility/_index|L51]]
proves every finite-modulus affine refinement fails, for all moduli
M, making the whole mod-M ladder a theorem with this page as its
machine-decided base case. The soundness gate (iii) is the sign wall
in operational form: the harness distinguishes D's failure geometry
from D''s even though both are UNSAT — the growth sits on the odd
path in D and on the even branch in D', exactly where the sign flip
of [[models_computation/L42_cousin_kill_rig/_index|L42]] relocates
it.

**Area frame.** [[models_computation/_index|The models_computation
chapter frames the certificate kill ladder this claim bases: the
machine-decided mod-2 case under L51's all-moduli theorem, and the
failure-geometry instrument on the sign wall]].

**How to verify.** Run `evidence/main.py` (quick ~0.13 s, 24 checks;
full ~0.22 s, 26 checks): it validates both parameter tables against
raw word-level simulators on a grid of cone points, decides both
classes for D and D' by exact Phase-I simplex (Fraction arithmetic,
Bland's rule, no floats), extracts and independently verifies Farkas
duals for every UNSAT, checks the pinned 7-constraint core and its
deletion-minimality (each single drop is SAT with a verified witness
point), exhibits an exact SAT witness for the mistranslated core
(the label-translation catch — see the
refute_the_unsat door), verifies D''s plain core {T2' corner,
T5' corner} with minimality, and runs two mutation-falsifiability
probes. Full mode re-derives the cores from the full systems by the
deletion filter. The hand-checkable infeasibility chain of the core
is in [_proof.md](_proof.md) and needs only pencil arithmetic.

**Standing.** Proved. The decision is machine-made but
exact: every arithmetic step is over Q, the simplex is deterministic
and terminating, and every UNSAT verdict carries an independently
re-checked Farkas dual, so the assumed base reduces to the encoding
argument (_proof.md, "Exact encoding") plus the word-level simulators — both
of which the evidence re-validates rather than assumes. Holding at
tier 1: an independent fresh-context refutation campaign re-derived
the transition relation on L18's canonical states from the
statement text alone, reproduced the system shapes exactly with its
own encoder before author contact (20 rows/9 vars plain, 44
rows/18 vars mod-2), decided all four systems UNSAT with its own
exact-rational simplex and self-verified Farkas certificates
(negative controls in both directions), established row-multiset
identity with the committed systems up to positive scaling on all
four, re-verified every committed author dual with a
solver-independent checker, extracted minimal cores by its own
deletion pass with minimality certified — the D mod-2 core is
exactly the statement's seven rows under family renumbering, and
the D' plain core is the hand-checkable two-corner pair — confirmed
the D' soundness gate, and ran an original mod-3/mod-4 refinement
extension (64 rows/27 vars and 92 rows/36 vars, both UNSAT with
verified certificates) beyond the committed grid. The campaign also
observed that the committed duals refute the decrease rows even
over free coefficients — stronger than the statement requires. The
honest dependencies are
[[models_computation/L18_regular_over_approximation/_index|L18]]
for the parameter table (re-validated in-run against the simulator,
so the computation is self-contained given the tag conventions) and
[[models_computation/L42_cousin_kill_rig/_index|L42]] for the D'
soundness gate's meaning. The core stated here is minimal with
respect to deletion, not guaranteed minimum-cardinality. An earlier
formulation of the core carried mistranslated T1/T7 parity labels
and was refutable as stated; the corrected core is the one above,
and the evidence keeps the catch falsifiable by exhibiting an exact
SAT witness for the mistranslated set (doors). No Lean declaration
is planned for this row; kernel status: not formalized.

## Roadmap

- [x] Proved: both classes decided UNSAT over Q by exact simplex with
  independently verified Farkas duals, the 7-constraint core
  hand-checkable on [_proof.md](_proof.md), the parity-welding
  post-mortem, and the D' soundness gate with its contrasting core.
- [x] Tier 1: an independent fresh-context campaign reproduced the
  system shapes from the statement text alone, decided all four
  systems with its own simplex and certificates, re-derived the
  cores, and extended the ladder to mod-3/mod-4 UNSAT beyond the
  committed grid.
- [x] The earlier mistranslated-core formulation disclosed and kept falsifiable
  by an exact SAT witness; adversarial program walled at
  [[models_computation/L43_affine_measure_unsat/doors/refute_the_unsat/_index|refute_the_unsat]].
- [ ] The non-affine certificate frontier (growth terms, matrix products with
  rotation blocks, lexicographic orders, the weak-decrease variant behind the
  margin normalization):
  [[models_computation/L43_affine_measure_unsat/doors/non_affine_certificates/_index|non_affine_certificates]].
- [ ] Core location as a sign-seeing instrument across the (m, b) rig family:
  [[models_computation/L43_affine_measure_unsat/doors/failure_geometry_diagnostics/_index|failure_geometry_diagnostics]].
- [ ] Kernel: no Lean declaration exists for this claim, and the
  blocker is L42's rig, not in the kernel — the statement is
  relative to L18's canonical state table, which the kernel carries
  (the `Collatz.L18` package renders the table), and to that rig,
  and the load-bearing step (the exact encoding reducing universal
  decrease on R to a finite cone system) is proved against both.
  With the table kernel-carried, the UNSAT verdicts themselves are
  small exact-arithmetic facts (the Farkas duals check by kernel
  rational arithmetic); the rig remains the gap.

**Next:**
1. Formulate one non-affine candidate class to decision-ready shape
   — the door names the surviving escape routes; nothing there is
   yet decidable-by-the-harness (non_affine_certificates).
2. Systematize the core-location diagnostic: classify WHERE each
   certificate class fails across the (m, b) rig family, not only
   whether (failure_geometry_diagnostics).
