---
name: theory/g0_cycles/L1_cycle_bijection
desc: |
  L1 (cycle bijection): explicit mutually inverse bijections between
  C-cycles (charter map) and T-cycles (shortcut map) on the positive
  integers, preserving odd elements exactly; trivial corresponds to
  trivial. Cycle exclusion and odd-element-count lower bounds
  transfer verbatim between the two conventions, while cycle lengths
  do not. Proved; map: C <-> shortcut T.
tags: []
sources: []
id: L1
statement: |
  Maps on the positive integers: charter map C(x) = x/2 for x even,
  3x + 1 for x odd; shortcut map T(x) = x/2 for x even, (3x+1)/2 for
  x odd. A cycle of a map is a finite nonempty set on which the map
  restricts to a cyclic permutation; the trivial cycles are
  {1, 4, 2} for C and {1, 2} for T. Define, for a C-cycle Gamma_C
  and a T-cycle Gamma_T: Phi(Gamma_C) := Gamma_C \ D with
  D := {3u + 1 : u in Gamma_C odd}, and Psi(Gamma_T) := Gamma_T
  union E with E := {3u + 1 : u in Gamma_T odd}. Then Phi maps
  C-cycles to T-cycles, Psi maps T-cycles to C-cycles, and they are
  mutually inverse bijections between the two sets of cycles.
  Corresponding cycles have exactly the same odd elements; a C-cycle
  of length p with w odd elements corresponds to a T-cycle of length
  p - w with the same w odd elements; the trivial cycles correspond.
  Consequently there are no nontrivial T-cycles on Z+ iff there are
  no nontrivial C-cycles on Z+, and any lower bound on the number of
  odd elements of a nontrivial cycle transfers verbatim between the
  two conventions. [map: C <-> shortcut T]
status: proved
tier: 1
lean: Collatz.L1.claim
depends_on: []
created: 2026-07-23T16:35:50Z
updated: 2026-09-18T13:45:00Z
---

# theory/g0_cycles/L1_cycle_bijection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1_cycle_bijection/_proof|_proof]]: Proof of L1 (cycle bijection) from the single fact that a map
restricted to its cycle has unique preimages inside the cycle.

[[theory/g0_cycles/L1_cycle_bijection/evidence/_index|evidence/]]: Machine evidence for L1: the Phi/Psi bridge verified on every
cycle found by exhaustive sweeps over positive and negative
starting ranges, plus structural and mutation checks.

***

**Significance.** This is the bridge that makes shortcut-map cycle exclusions
state charter-map conclusions. The whole cycle area works on the shortcut map
T, whose cycle equation
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]])
is the Diophantine engine; the charter conjecture is stated for C. The
bijection converts every T-side exclusion into a C-side exclusion verbatim,
and conversely. It also pins down exactly which quantities are
convention-independent: *odd-element counts* transfer unchanged (corresponding
cycles have identical odd elements), while *cycle lengths* differ (p versus
p - w). Bounds counted in odd elements -- such as the cycle-length floor of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]], the
conditional cycle length floor -- therefore apply in both conventions
without translation, whereas any statement counted in total cycle length must
name its map. The literature states cycle bounds in both conventions; this
claim makes the distinction harmless for cycle exclusion.

**Kernel note.** The kernel form (the `lean:` declaration) packages:
Phi and Psi acting on cycles with odd-filter preservation and the length
arithmetic, the two round-trip identities, the trivial-cycle correspondences,
the nontrivial-exclusion equivalence, and the odd-count bound transfer, with
cycles as finite sets of naturals on which the map restricts to a cyclic
permutation. The cycle equation's kernel form
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]) lives on the
integers via periodic points; chaining the two kernel statements requires a
bridging declaration identifying the two cycle encodings, which does not
exist in this tree -- recorded here so it is not forgotten.

**How to verify.** [_proof.md](_proof.md) is self-contained; the only tool is
that every element of a cycle has exactly one preimage inside the cycle.
`evidence/main.py` re-runs the bridge on every cycle it can find:
Psi-expansion and Phi-contraction round-trip on the trivial positive T-cycle
and on the three negative cycles (through -1, -5, -17; the construction is
map-generic and works verbatim on negative integers), exhaustive sweeps under
BOTH maps confirming these are the only T-cycles and the only C-cycles in the
searched ranges (with Phi bijecting the C-census onto the T-census directly),
odd-element and
length bookkeeping on each, and a mutation check that a corrupted insertion
rule is caught. Runtime is under a second (`--quick` and the full sweep
alike).

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with green machine evidence. Tier 1 on a filed record: the whole statement,
proof and evidence at revision `c4f6a0b77` survived an independent
fresh-context refutation-charge review (reviewer: fresh-context session,
Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** with tier 1
asserted by a separately spawned fresh-context grader (Claude Fable 5.1),
distinct from author and reviewer; the record -- report, grade, the
reviewer's set-level leg and six planted controls, and the outputs captured
at filing -- is retained under
[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_c4f6a0b77/_index|evidence/verify/refutation_review_c4f6a0b77/]],
whose filing page names the subject revision and paths, the reviewer and the
grader by role and model, and the dependency rows read; this card records
the tier citing that grade (`grade.md`) and the report (`report.md`) and
asserts none of its own. The review re-derived both constructions from the
unique preimage inside a cycle, the round trips, the trivial correspondence
and both consequence sentences; reran the author evidence in both modes;
reproduced the bijection by a structurally different set-level route on 13
map families with 79 C-cycles and 79 T-cycles; and planted six one-line
controls on the author harness, each caught. The grader re-derived the two
constructions and the round trips, reran the author evidence, the leg and
every planted copy, and made its own set-level check on the four census
pairs. Four findings, none a counterexample or a defect in a load-bearing
step, recorded on the record page and as a Roadmap item here, none applied:
the closing consequence sentence, read literally, would let the transferred
bound's threshold reference the map-dependent cycle length, under which
reading a length-relative T-bound (every T-cycle on Z+ has w >= p'/2) would
fail for any nontrivial C-cycle (every C-cycle has w <= p/2); the grader
ruled the natural reading operative -- a threshold not depending on cycle
length, which is what the proof proves and its Remark 1 delimits -- and the
acceptance covers the statement under that reading; the `main.py` link row
of `evidence/_index.md` carries the generated placeholder description; the
Phi-side harness legs draw their falsifiability from the negative census
members; and the proof's Remark 2 rests on x_0 != 0, which holds on Z \ {0}.
No premise is consumed (`depends_on: []`; neither the statement nor the proof
names another claim), so the acceptance holds unconditionally. The
acceptance covers the statement field, [_proof.md](_proof.md) and
`evidence/main.py` as they stand at `c4f6a0b77`, which are the current text:
`git diff c4f6a0b77` on this folder shows only this card's `tier:` line,
`updated:` stamp and body from Standing onward, the `verify/` row and
`updated:` stamp in `evidence/_index.md` and the added `evidence/verify/`
record; any edit to the statement field is a new subject needing its own
review, and the wording tightening the review recommends is an open Roadmap
item, an edit to a reviewed byte disclosed here when made. The declaration
named in the `lean:` field, `Collatz.L1.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its module's `Fidelity.lean` carries the author's restatement
pins. Tier 2 remains open: the grade says nothing about Lean fidelity, and no
independent whole-statement fidelity audit of `Collatz.L1.claim` is retained
(no report, grade or decision record with subject revision, scope and
verdict).

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's map-convention anchor: the bridge
through which every shortcut-map exclusion states a charter-map
conclusion]].

## Roadmap

- [x] Proved by the self-contained argument in [_proof.md](_proof.md), with
  green machine evidence (the bridge re-run on every cycle found by
  exhaustive sweeps under both maps, plus mutation checks).
- [x] Tier 1: filed at `evidence/verify/refutation_review_c4f6a0b77/` -- the
  subject revision and paths, the fresh-context reviewer's report with its
  restatement, fifteen attacks and verdict refutation-failed, the reviewer's
  set-level leg and six planted controls with the outputs captured at filing,
  and the grade PASS with tier 1 asserted by a grader distinct from author
  and reviewer.
- [ ] Tier 2: the kernel declaration and its axiom audit are in place; what is
  missing is an independent whole-statement fidelity audit of `Collatz.L1.claim`
  under the verification contract, with its report (subject revision, paths,
  verdict), a distinct grader's accepted grade, the non-author clean gate and,
  where one applies, the promotion decision record retained under
  `evidence/verify/`. The tier-1 grade says nothing about Lean fidelity.
- [ ] Items arising from the review's findings; an edit to a reviewed byte
  is disclosed on the standing line when made. The reviewer's suggested
  repair, which the grade recommends as a separate statement edit: a
  tightening of the closing consequence sentence so that the transferred
  lower bound is one whose threshold does not refer to the cycle's length
  (Finding 1), which refreezes the statement and needs its own review. This
  card's own follow-ups to the informational findings, for which the report
  suggests no repair: a possible gloss on the proof's Remark 2 that the
  nonemptiness step uses x_0 != 0, so the remark holds on Z \ {0}
  (Finding 4); a possible positive-only failing input for the Phi-side legs,
  or a note in the evidence that their falsifiability rests on the negative
  census members (Finding 3). The `main.py` link row of
  `evidence/_index.md`, whose "..." is the generated placeholder for a
  non-page file and has no `desc:` source to edit (Finding 2), is flagged in
  the grade for the integrator and has no edit here. None affects the
  verdict.
- [ ] Kernel-side bridge: a declaration identifying this claim's cycle
  encoding (finite sets) with the periodic-point encoding of
  [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]], so the two kernel
  statements chain -- recorded in the kernel note above, absent from this
  tree.

**Next:**

1. Mint the L1/L2 encoding-bridge declaration in the Lean corpus -- the one
   missing link the kernel note records.
