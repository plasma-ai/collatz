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
  N_c = max(1, ceil(rho_c * g_end(c) / K_c)), where
  rho_c = sum over i = 1..L_c of 3^{L_c-i} * 2^{s_{i-1}}, s_i
  being the sum of the class's first i block valuations (s_0 = 0);
  (C5) every odd n with
  1 < n < N** := max(max_c N_c, floor(gmax/gmin) + 1) has a
  Syr-orbit reaching 1, verified by direct finite computation. If a
  schema-v1 certificate exists, then for every n >= 1 the C-orbit
  of n reaches 1. [map: Syr -> C]
status: proved
tier: 1
lean: Collatz.L26.claim
depends_on: [L24, L25]
created: 2026-07-23T12:20:00Z
updated: 2026-11-29T03:56:33Z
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
is a reusable template for certificate spaces that change (C1) or (C2).

**Honesty: the instance space of this schema is empty.**
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] proves that no
schema-v1 certificate exists for the potential family this schema is built
on -- the trailing-ones classes defeat every finite partition, window
choice, and bounded-depth gauge. The space is empty before any gauge
enters: (C1) and (C2) alone cannot hold together, since in a finite
partition the class of -1/3 mod 2^D, D the largest depth, has no
determined block, as the graded review under
[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
records; the same holds of any richer space that keeps (C1) and (C2).
The implication proved here is a theorem
regardless (a conditional with an unsatisfiable antecedent is still a
theorem, and the proof derives the conclusion from the certificate, never
from the conjecture); its standing value is threefold: the block algebra
(B1)/(B2) on the proof page, which
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] and
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] consume;
the reduction
template, reusable for certificate spaces that change (C1) or (C2); and
the precise schema definition that makes the emptiness
theorem [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] possible
to state and prove at all.

**The base-case bound carries a stall guard.** (C5) demands base cases up to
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
certificate, and none exists (below). The repaired statement field survived
an independent fresh-context refutation-charge review of
the statement field, [_proof.md](_proof.md) and `evidence/main.py` as they
stood on 2026-10-07 (reviewer: fresh-context session, Claude Opus 5.5;
verdict **refutation-failed**: the statement's class-determined (C2) is
equivalent to the proof's iterated (B1), (C3) and (C4) give the window
obligation exactly at the class members n >= N_c, the guard in N** makes the
discretized potential drop strictly, and the L24 instantiation and the L25
transfer are exact), graded **PASS** by a separately spawned fresh-context
grader (Claude Opus 5.5), distinct from author and reviewer, who asserted
tier 1 for the whole statement field; the record is retained under
[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the filing facts. The grade's PASS is the
tier-1 acceptance under `docs/verification.md`: this card cites the grade
(`grade.md`) and the report (`report.md`) and asserts no tier of its own.
The reviewer read the commissioner's extraction of the subject,
`docs/verification.md` whole, the Tiers section of `docs/anatomy.md`,
`evidence/main.py`, [_proof.md](_proof.md) (only to confirm the
extraction) and the L24 and L25 rows of `wiki/standing.md` and
`wiki/lemmas.md`, and did not open this card. The report discloses
exposure outside that read set: a directory listing showed the names
`evidence/_index.md`, `evidence/verify/_index.md` and
`evidence/verify/refutation_review/`, with no contents read, and the
standing table showed the rows of the unrelated claims L1-L14, L302, L303
and L585. The grader ruled the exposure immaterial by the content test:
nothing in the report could only have come from it, the folder names
tell no more than the assignment did, and the rows carry no mathematics of
L26. The reviewer ran two exact legs of its own (`legs.py`, output
`legs_output.txt`); the grader re-derived the load-bearing steps, reran the
evidence and the legs, and added exact checks of its own
(`grader_checks.py`), among them that (C1) and (C2) alone make the
antecedent unsatisfiable for the maps 3n+1, 3n-1 and 5n+1. Two findings,
neither load-bearing nor touching the statement field, are open repairs
(Roadmap). F1: Remark 4 of [_proof.md](_proof.md) cites an exhaustive probe
of all classes with d_c <= 10 that `evidence/main.py` does not ship, and its
"max slack 0" is true only as max_c (s_c - (d_c - 1)) = 0, the room
(d_c - 1) - s_c over nonempty full windows ranging from 0 to 8. F2:
`check_class` in `evidence/main.py` does not check L_c >= 1, so
`check_class({"r": 1, "d": 5, "L": -1}, 0, {}, Fraction(9, 10))` returns
`(True, "ok", 2)`, and Remark 1's "implements the checks (C1)-(C4)
exactly" overstates the checker's input validation; an accepted negative L
always stands for a genuine window of positive length, so the checker is
not unsound. The acceptance applies to the statement field,
[_proof.md](_proof.md) and `evidence/main.py` as they stood on 2026-10-07,
and not to `evidence/_index.md`. The statement field and `evidence/main.py`
are the current text. [_proof.md](_proof.md) differs from the reviewed text
in Remark 2 only, which now also says that (C1) and (C2) alone empty the
schema, as the grade observes, and limits its sentence on reuse to spaces
that change (C1) or (C2); that touches no statement, proof step, code or
input. The repairs of
F1 and F2 that the grade specifies (ship the probe and say "attained
(minimum room 0)"; reject any L_c that is not an integer at least 1) leave
the acceptance in force when made and disclosed here as the place where the
current text differs from the reviewed text; any change to the statement
field needs a fresh blind review. The acceptance is in force only while
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] and
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] stand at
tier at least 1 with no stale mark in the live ledger; both do (L25's own
acceptance is conditioned on L24). Should either later
read tier 0 or carry a stale mark for any reason, the same condition takes
this acceptance out of force and this card says so; should either be
refuted or return to open, this claim also becomes stale under the standing
rules. Tier 2 is not asserted: the review read no Lean file. The earlier
record
[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
reviewed the statement field, [_proof.md](_proof.md), `evidence/_index.md`
and `evidence/main.py` as they stood on 2026-09-18 (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS**
by a separately spawned fresh-context grader (Claude Fable 5.1), who
asserted tier 1 for the statement field as it then stood. Since that
review, the statement's (C4) threshold clause has been corrected from
using rho_c undefined
to defining it inline as rho_c = sum over i = 1..L_c of
3^{L_c-i} * 2^{s_{i-1}}, s_i the sum of the class's first i block
valuations, exactly (B2) of [_proof.md](_proof.md) and `affine_data` in
`evidence/main.py` (that record's Finding 2). The corrected statement field
is a new frozen subject, so the earlier record warrants no tier for it; it
stays retained as the warrant of the statement as it stood on 2026-09-18.
Its Finding 1 is that the antecedent is unsatisfiable by (C1) and (C2)
alone -- with d_max the largest class depth, the odd residue -3^{-1} mod
2^{d_max} lies in some class (r_c, d_c) by (C1), so v2(3 r_c + 1) >= d_c and
the members r_c and r_c + 2^{d_c} have different first valuations, so that
class's first block is not class-determined, against (C2) with L_c >= 1;
hence no schema-v1 certificate exists and the theorem holds vacuously, by
an argument that uses only that 3 and 1 are odd and so applies to the maps
3n-1 and 5n+1 as well. This sharpens the emptiness disclosure above, which
credits the emptiness to
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] and the
potential class: (C1)+(C2) force it before gamma, q or any threshold is
read. Its Finding 4 is the present F1. Its Findings 3 and 5 remain open
repairs (Roadmap): `evidence/main.py` never exercises the accepted path of
`check_certificate`, where N** is assembled, and a planted mutation
dropping its +1 passes the harness (by Finding 1 that path is unreachable
for any certificate on any of the three maps); and the docstring's mode
line misdescribes `--quick`, `class_window` having no depth guard beyond
its `v >= d` test.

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
four non-blocking evidence and remark repairs.

- [x] Proved by the self-contained argument in [_proof.md](_proof.md).
- [x] Tier 1: filed at `evidence/verify/refutation_review_2/` for the
  statement field, [_proof.md](_proof.md) and `evidence/main.py` as they
  stood on 2026-10-07 -- the subject by date and paths, the fresh-context
  reviewer's report with its restatement, attacks and verdict
  refutation-failed, the reviewer's legs, the grader's own checks, and the
  grade PASS by a grader distinct from author and reviewer, asserting tier
  1 in force while L24 and L25 stand at tier at least 1 with no stale
  mark. The earlier record `evidence/verify/refutation_review/` warrants
  the statement as it stood on 2026-09-18 and no tier for the repaired
  statement.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L26.claim`
  against the statement of record -- the subject by date and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. Neither filed
  review read a Lean file, and both grades declined tier 2 on that ground.
- [ ] The reviews' remaining non-blocking repairs, each an edit to a
  reviewed byte to be disclosed on the standing line when made (the
  earlier review's Finding 2, the inline rho_c, has been made, see
  Standing): Remark 4's unshipped probe and its "max slack 0" summary, true
  as max_c (s_c - (d_c - 1)) = 0 (F1 of `refutation_review_2/`, the earlier
  Finding 4; the grade's repair ships the probe in `evidence/main.py` and
  says "attained (minimum room 0)"); `check_class` accepting L_c < 1, which
  Remark 1's "exactly" overstates (F2; the grade's repair rejects any L_c
  that is not an integer at least 1); the accepted path of
  `check_certificate` in `evidence/main.py`, which no leg exercises and
  which Remark 1 of [_proof.md](_proof.md) describes as live (the earlier
  Finding 3); the docstring's `--quick` mode line (the earlier Finding 5).
  F1 and F2 made as the grade specifies leave the tier-1 acceptance in
  force.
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
