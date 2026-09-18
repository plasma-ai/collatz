---
name: theory/spine_potential/L26_schema_v1_reduction
desc: |
  L26 (schema v1 reduction): a schema-v1 certificate -- a finite,
  exactly-checkable list of residue-class window obligations for the
  gauged size potential, with verified base cases -- implies that
  every C-orbit reaches 1. The finite-obligation framework theorem.
  Proved; map: Syr -> C.
tags: []
sources: []
id: L26
statement: |
  A schema-v1 certificate consists of: a gauge depth tau >= 0; a
  table gamma of positive rationals on the odd residues mod 2^tau
  (read gamma as constantly 1 when tau = 0); a rational margin q
  with 0 < q < 1; and a finite list of classes (r_c, d_c) -- odd
  residues r_c mod 2^{d_c} -- with window lengths L_c >= 1, such
  that: (C1) the classes partition the odd integers; (C2) each
  class's first L_c Syracuse block valuations are class-determined,
  with total valuation s_c <= d_c - 1; (C3) d_c >= tau and
  d_c - s_c >= tau; (C4) the leading coefficient
  K_c = q * g_start(c) * 2^{s_c} - 3^{L_c} * g_end(c) is positive,
  where g_start(c), g_end(c) are the gamma values at the window's
  start and end residues mod 2^tau, with threshold
  N_c = max(1, ceil(rho_c * g_end(c) / K_c)); (C5) every odd n with
  1 < n < N** := max(max_c N_c, floor(gmax/gmin) + 1) has a
  Syr-orbit reaching 1, verified by direct finite computation. If a
  schema-v1 certificate exists, then for every n >= 1 the C-orbit
  of n reaches 1. [map: Syr -> C]
status: proved
tier: 1
lean: Collatz.L26.claim
depends_on: [L24, L25]
created: 2026-07-23T12:20:00Z
updated: 2026-09-18T13:40:00Z
---

# theory/spine_potential/L26_schema_v1_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L26_schema_v1_reduction/_proof|_proof]]: Proof of L26 (schema v1 reduction): block algebra (B1)/(B2),
the certificate conditions, and the discretized-potential descent
argument instantiating L24.

[[theory/spine_potential/L26_schema_v1_reduction/evidence/_index|evidence/]]: Machine evidence for L26: block-algebra cross-checks over three
maps, a standalone exact-arithmetic certificate checker, threshold
exactness in both directions, stall-guard legs, and mutation
falsifiability.

***

**Significance.** This is the finite-obligation framework theorem for the
gauged size potential Phi(n) = n * gamma(n mod 2^tau): it converts a finite,
exactly-checkable certificate -- residue classes, window lengths, a
bounded-depth gauge, a rational margin, verified base cases -- into the full
charter conclusion. Every condition is decidable by exact integer and
rational arithmetic, so the certificate side is entirely mechanical; the
mathematics is concentrated here, verified once. The reduction pipeline
(discretize the rational potential, transfer descent, guard positivity,
instantiate [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]],
finish through [[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]])
is a reusable template for richer certificate spaces.

**Honesty: the instance space of this schema is empty.**
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] proves that no
schema-v1 certificate exists for the potential family this schema is built
on -- the trailing-ones classes defeat every finite partition, window
choice, and bounded-depth gauge. The implication proved here is a theorem
regardless (a conditional with an unsatisfiable antecedent is still a
theorem, and the proof derives the conclusion from the certificate, never
from the conjecture); its standing value is threefold: the block algebra
(B1)/(B2) on the proof page, which
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] and
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] consume;
the reduction
template, reusable verbatim for certificate spaces with richer gauges or
stopping rules; and the precise schema definition that makes the emptiness
theorem [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] possible
to state and prove at all.

**The base-case bound N** carries a stall guard.** (C5) demands base cases up to
max(max_c N_c, floor(gmax/gmin) + 1), not merely max_c N_c. The second term is
load-bearing: above it, Phi(n) >= n * gmin > gmax forces the discretized
potential to be positive, and without positivity the descent transfer yields no
strict decrease (see
[[research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall/_index|the stall
door]]).

**How to verify.** [_proof.md](_proof.md) is self-contained given L24 and
L25: it proves the block determination and affine window facts (B1)/(B2),
defines the certificate exactly, and runs the descent argument.
`evidence/main.py` cross-checks (B1)/(B2) over three maps (3n+1, 3n-1,
5n+1) -- valuation sequences and landing residues both checked directly
against actual orbits -- implements the full certificate checker in exact
arithmetic
(recomputing windows from (B1), never assuming the certificate's own
claims), verifies threshold exactness in both directions, exercises the
stall guard, and proves the harness falsifiable by mutation.

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md); the conclusion is conditional on a schema-v1
certificate, and none exists (below). The whole statement field survived an
independent fresh-context refutation-charge review of the statement field,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as they
stood at revision `c4f6a0b77` (reviewer: fresh-context session, Claude
Fable 5.1; verdict **refutation-failed**: the statement is a conditional
whose shape it exposes, the proof of the implication is correct at every
load-bearing step, and the author evidence reruns green in both modes),
graded **PASS** by a separately spawned fresh-context grader (Claude Fable
5.1), distinct from author and reviewer, who asserted tier 1 for the whole
statement field; the record is retained under
[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/_index|evidence/verify/refutation_review_c4f6a0b77/]],
whose filing page names the subject revision and paths, the reviewer and
the grader by role and model, and the dependency reading. The reviewer
read the frozen extraction (the statement field, [_proof.md](_proof.md),
`evidence/_index.md`, `evidence/main.py`, the statement fields of L24 and
L25 and the three standing rows), `wiki/verification.md` and the Tiers
section of `wiki/anatomy.md`, and nothing else. The review re-derived
(B1)/(B2), proved the statement's "class-determined" and the proof's
"iterating (B1) determines" equivalent, re-derived the two-way (C4)
threshold, the discretized descent with its stall guard and the L24 and
L25 instantiations, searched for a real certificate, reran the evidence
and planted seven controls on the harness (retained as
`independent_checks.py` and `planted_controls.sh`, the controls as diffs
under `planted/`); the grader re-derived both load-bearing steps and
Finding 1, reran the evidence, the reviewer's leg and the controls, and
added exact-arithmetic checks of its own (`grader_checks.py`). Five
findings, none load-bearing. Finding 1: the antecedent is unsatisfiable by
(C1) and (C2) alone -- with d_max the largest class depth, the odd residue
-3^{-1} mod 2^{d_max} lies in some class (r_c, d_c) by (C1), so
v2(3 r_c + 1) >= d_c and the members r_c and r_c + 2^{d_c} have different
first valuations, so that class's first block is not class-determined,
against (C2) with L_c >= 1; hence no schema-v1 certificate exists and the
theorem holds vacuously, by an argument that uses only that 3 and 1 are
odd and so applies to the maps 3n-1 and 5n+1 as well. This sharpens the
emptiness disclosure above, which credits the emptiness to
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] and the
potential class: (C1)+(C2) force it before gamma, q or any threshold is
read. Findings 2-5, recorded on the record page and not applied: rho_c is
used in the statement field's N_c but defined only by (B2) on
[_proof.md](_proof.md) and identically by `affine_data` in
`evidence/main.py` (the proof page is part of the reviewed subject, so the
claim is well-defined as reviewed); `evidence/main.py` never exercises the
accepted path of `check_certificate`, where N** is assembled, and a
planted mutation dropping its +1 passes the harness (by Finding 1 that
path is unreachable for any certificate on any of the three maps); Remark
4's exhaustive probe is not shipped in `evidence/main.py`, and its "max
slack 0" is true as max_c (s_c - (d_c - 1)) = 0 and false as "every class
has zero slack"; and the docstring's mode line misdescribes `--quick`,
`class_window` having no depth guard beyond its `v >= d` test. The grade's
PASS is the tier-1 acceptance under `wiki/verification.md`: this card
cites the grade (`grade.md`) and the report (`report.md`) and asserts no
tier of its own. The acceptance is in force only while
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] and
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] stand at
tier at least 1 with no stale mark in the live ledger; both do at
`c4f6a0b77` and at this filing (L25's own acceptance is conditioned on
L24). Should either later read tier 0 or carry a stale mark for any
reason, the same condition takes this acceptance out of force and this
card says so; should either be refuted or return to open, this claim also
becomes stale under the standing rules. No read-set exposure is disclosed
in the report or found by the grader's content test, so no materiality
ruling was needed. The acceptance applies to the statement field,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as they
stand at `c4f6a0b77`, which are the current text:
`git diff c4f6a0b77 HEAD -- collatz/theory/spine_potential/L26_schema_v1_reduction`
shows only this card's `tier:` line, `updated:` stamp and body, the
`verify/` row and `updated:` stamp in `evidence/_index.md` and the added
`evidence/verify/` pages; the four non-blocking repairs the grade leaves
to the author (Findings 2-5) are open Roadmap items, each an edit to a
reviewed byte disclosed here when made, Finding 2's inline definition of
rho_c to reproduce (B2)'s exactly.

**Kernel surface.** The Lean triple `Collatz.L26.statement` /
`Collatz.L26.claim` (module `Collatz.SpinePotential.L26_SchemaV1Reduction`)
renders the whole statement in the equivalent universal form -- for every
gauge depth, gauge table, margin, and finite class list satisfying the data
shape and (C1)-(C5), the charter conclusion holds -- with the certificate
data as eight named parts (`gaugeTable`, `margin`, `classList`,
`partitionC1`, `windowsC2`, `gaugeLegibleC3`, `decreaseC4`, `baseCasesC5`),
and passes the axiom audit on the standard trio. Rendering conventions,
each licensed by the statement's own text: the "if a schema-v1 certificate
exists" reading is exhibited in the fidelity file as a definitional
consequence of the universal form; (C2)'s class-determined window data are
read off a computable (B1) iterator whose defining property -- on every
class member the iterator's valuations are the member's actual first-L_c
Syracuse block valuations, with the (B2) affine window identity -- is
certified against actual orbits; (C2)'s bound s_c <= d_c - 1 is rendered
literally, as the statement of record keeps it; the thresholds' ceiling and
the stall guard's floor are `Int.ceil`/`Int.floor` with `toNat` exact under
the shape conditions; "verified by direct finite computation" in (C5) is
the corpus evidence contract for exhibiting concrete certificates, not
additional mathematical content, so no Lean-side content corresponds to
it; the conclusion is Core's `CollatzConjectureC`, verbatim. The kernel
proof runs the proof page's route: the block algebra (B1)/(B2), the
discretized potential with its descent-transfer and positivity halves, the
(C4) obligation at threshold by cross-multiplication, and the L24
instantiation on the odd positives discharged through the Syracuse-side
certificate-transfer component of `Collatz.L25.claim` -- exactly the
prose's "Instantiating L24 ... L25 then gives the charter conclusion". The
kernel proof passes the axiom audit, but the review read no Lean file and
no independent whole-statement fidelity audit of it is retained, so the
grade declined tier 2 and the kernel proof does not raise the tier beyond
1 until such an audit is reviewed, graded and filed with the non-author
clean-checkout Lean gate.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's framework theorem: the
schema-v1 object whose block algebra and reduction template the
emptiness theorems consume]].

## Roadmap

Both doors walled, the card's standing value (the block algebra, the
reduction template, the precise schema definition) is delivered to its
consumers, and the kernel surface is landed; open only on tier 2 and on
the review's four non-blocking repairs.

- [x] Proved by the self-contained argument in [_proof.md](_proof.md).
- [x] Tier 1: filed at `evidence/verify/refutation_review_c4f6a0b77/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, attacks and verdict refutation-failed, the reviewer's
  independent leg and planted controls, the grader's own checks, and the
  grade PASS by a grader distinct from author and reviewer, asserting tier
  1 in force while L24 and L25 stand at tier at least 1 with no stale
  mark.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L26.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. The filed
  review read no Lean file, and its grade declined tier 2 on that ground.
- [ ] The review's non-blocking repairs, each an edit to a reviewed byte to
  be disclosed on the standing line when made: rho_c named inline in the
  statement field, reproducing (B2)'s definition exactly (Finding 2); the
  accepted path of `check_certificate` in `evidence/main.py`, which no leg
  exercises and which Remark 1 of [_proof.md](_proof.md) describes as
  live (Finding 3); Remark 4's unshipped probe and its "max slack 0"
  summary, true as max_c (s_c - (d_c - 1)) = 0 (Finding 4); the
  docstring's `--quick` mode line (Finding 5).
- [x] Evidence green: the block algebra over three maps, the standalone
  exact-arithmetic certificate checker, threshold exactness in both
  directions, the stall guard, and mutation falsifiability.
- [x] Both doors walled:
  [[research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall/_index|psi_zero_stall]]
  by (C5)'s N** term,
  [[research/spine_potential/schema_v1_reduction_l26/doors/threshold_slack/_index|threshold_slack]]
  by the two-directional (C4) equivalence.
- [x] The instance-space emptiness is disclosed on the card:
  [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] proves no
  schema-v1 certificate exists; the implication stands as a theorem
  regardless.
- [x] Kernel surface: `Collatz.L26.statement` / `Collatz.L26.claim`
  render the whole statement (universal certificate form, eight named
  parts, the (B1) iterator's defining property certified against
  actual orbits in the fidelity file); the L24 instantiation is
  discharged through the Syracuse-side transfer component of
  `Collatz.L25.claim`, exactly the prose proof's route.

## Research

Approaches and exploratory work concerning L26 are collected in
[[research/spine_potential/schema_v1_reduction_l26/_index|its research collection]].
