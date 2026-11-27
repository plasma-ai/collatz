---
name: theory/g0_cycles/L1_cycle_bijection
desc: |
  L1 (cycle bijection): explicit mutually inverse bijections between
  C-cycles (charter map) and T-cycles (shortcut map) on the positive
  integers, preserving odd elements exactly; trivial corresponds to
  trivial. Cycle exclusion and constant lower bounds on the
  odd-element count transfer verbatim between the two conventions,
  while cycle lengths do not. Proved; map: C <-> shortcut T.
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
  no nontrivial C-cycles on Z+, and for every constant B, every
  nontrivial T-cycle on Z+ has at least B odd elements iff every
  nontrivial C-cycle on Z+ does (a threshold that refers to anything
  other than the cycle's odd elements, such as its length, need not
  transfer). [map: C <-> shortcut T]
status: proved
tier: 1
lean: Collatz.L1.claim
depends_on: []
created: 2026-07-23T16:35:50Z
updated: 2026-11-11T03:54:09Z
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
with green machine evidence. L1 stands at tier 1 on the acceptance filed under
[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
as `grade.md`, a **PASS** grade by a fresh-context grader (Claude Opus 5.5) on
the refutation-charge whole-claim review filed there as `report.md` by a
fresh-context reviewer (Claude Opus 5.5), verdict **refutation-failed**; under
`docs/verification.md` "Independence and the assignment" this PASS is itself the
tier-1 acceptance. The subject is the statement field, the proof,
`evidence/_index.md` less its `verify/` link row, `evidence/main.py` and the
three `tools/core` modules it imports, as frozen at 2026-11-11T00:19:14Z and
preserved byte for byte under `evidence/assets/frozen_subject/`. The acceptance
covers that `statement:` field byte for byte, which is the card's statement
field, read with its parenthetical as the grade rules: the correspondence does
not carry across a threshold that refers to anything other than the cycle's odd
elements, such as its length (corresponding cycles differ in length by w >= 1).
It does not cover the other reading, that some such threshold fails on Z+, which
would assert that a nontrivial positive cycle exists and which the record does
not warrant. Any change to the `statement:` field makes a new subject, which
needs a fresh blind review and takes no tier from this record. The reviewer
disclosed one exposure: a directory listing showed the names of three files in
the preparer's folder (`build_subject.py`, `build_assignment.py` and
`assignment_template.md`), none opened. The grade rules it immaterial, since
nothing in the report could only have come from those names and no attack
followed them. The grade also rules immaterial that the record's folder name and
the manifest's note on the cut row told the reviewer an earlier review exists,
without its content or verdict. The reviewer reported eight defects, D1-D8,
which the grader confirmed; none is load-bearing: none is a counterexample to
the statement or a gap in proof steps (1)-(4). The current text differs from the
reviewed text in two places, both corrections the grade words exactly, outside
the statement field and made as worded: Remark 1 of [_proof.md](_proof.md) reads
"corresponds to a T-cycle of length p - w" in place of "is a T-cycle of length
p - w" (D1), and Remark 2 opens "Nothing above uses positivity beyond the
elements being nonzero. With 'cyclic permutation' read strictly (one cycle
covering the set), the construction and steps (1)-(3) work verbatim for cycles
on the negative integers;" in place of "Nothing above uses positivity. The
construction and all four steps work verbatim for cycles on the negative
integers;" (D3). The grade's conditions are met as the record's page states: the
acceptance binds the reviewed statement field under the ruled reading (C1); the
record names the snapshot (C2); the report's text and both legs with their
outputs are filed unchanged, the reviewer's returned message is not filed, and
the filing note's identity edit is listed on the record's page (C3); and this
paragraph and the evidence pages state the verdict in full, this PASS as the
tier-1 acceptance, D1-D8 as non-load-bearing, the parenthetical's reading and
the role-and-model attributions (C4). The same folder holds an earlier grade of
the review, VOID because it was made before the report was filed, which warrants
nothing. The earlier record under
[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
examined the statement field, [_proof.md](_proof.md) and `evidence/main.py` as
they stood on 2026-09-18, when the closing consequence sentence said that any
lower bound on the number of odd elements of a nontrivial cycle transfers
verbatim: a refutation-charge review by a fresh-context reviewer (Claude Fable
5.1), verdict **refutation-failed**, graded **PASS** with tier 1 asserted by a
fresh-context grader (Claude Fable 5.1). It is not a review of this statement
and warrants no tier for it; its Finding 1 recommended the constant-B wording
the statement carries. No premise is consumed (`depends_on: []`), so no
promotion order applies. The declaration named in the `lean:` field,
`Collatz.L1.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
`oddBoundTransfer` part states the transfer for every constant B, and its
module's `Fidelity.lean` carries the author's restatement pins. Tier 2 remains
open: no record says anything about Lean fidelity, and no independent
whole-statement fidelity audit of `Collatz.L1.claim` is retained (no report,
grade or decision record with subject revision, scope and verdict).

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's map-convention anchor: the bridge
through which every shortcut-map exclusion states a charter-map
conclusion]].

## Roadmap

- [x] Proved by the self-contained argument in [_proof.md](_proof.md), with
  green machine evidence (the bridge re-run on every cycle found by
  exhaustive sweeps under both maps, plus mutation checks).
- [x] A fresh-context refutation-charge review of the statement, proof and
  evidence as they stood on 2026-09-18, filed at
  `evidence/verify/refutation_review/`: the subject revision and paths, the
  reviewer's report with its restatement, fifteen attacks and verdict
  refutation-failed, the reviewer's set-level leg and six planted controls with
  the outputs captured at filing, and the grade PASS with tier 1 asserted by a
  grader distinct from author and reviewer. It covers that earlier wording, not
  the repaired statement.
- [x] The review's Finding 1 tightening, which its grade recommended as a
  separate statement edit: the closing consequence sentence states the transfer
  for every constant B (statement field, the proof's step (4) and summary).
- [x] A fresh blind refutation-charge whole-claim review of the repaired
  statement, proof and evidence as frozen at 2026-11-11T00:19:14Z, filed at
  `evidence/verify/refutation_review_2/` with the frozen text under
  `evidence/assets/frozen_subject/`: the reviewer's report (fresh-context
  session, Claude Opus 5.5; verdict refutation-failed; the unique-preimage
  step, both orbit walks and the consequence sentences re-derived, a
  parity-vector census over 13 maps 3x + k, an audit of the author evidence;
  defects D1-D8, none load-bearing) with its two legs and their outputs, an
  earlier VOID grade made before the report was filed, and the PASS grade by
  a distinct fresh-context grader (Claude Opus 5.5), the tier-1 acceptance,
  with the grader's checks. D1 and D3 are corrected in [_proof.md](_proof.md)
  as the grade words them; D8, the parenthetical's ambiguity, is settled by
  the grade's ruled reading and needs no statement edit.
- [ ] Tier 2: the kernel declaration and its axiom audit are in place; what is
  missing is an independent whole-statement fidelity audit of `Collatz.L1.claim`
  under the verification contract, with its report (subject revision, paths,
  verdict), a distinct grader's accepted grade, the non-author clean gate and,
  where one applies, the promotion decision record retained under
  `evidence/verify/`. The tier-1 grade says nothing about Lean fidelity.
- [ ] Items arising from the 2026-09-18 review's informational findings, for
  which its report suggests no repair: a possible positive-only failing input
  for the Phi-side legs, or a note in the evidence that their falsifiability
  rests on the negative census members (Finding 3). The `main.py` link row of
  `evidence/_index.md`, whose "..." is the generated placeholder for a
  non-page file and has no `desc:` source to edit (Finding 2), is flagged in
  that grade for the integrator and has no edit here. Its Finding 4, that
  Remark 2's nonemptiness step uses x_0 != 0, is met by the D3 wording of
  Remark 2 ("beyond the elements being nonzero"). None affects a verdict.
- [ ] The second review's open defects, each a correction outside the
  statement field that its grade welcomes but does not pre-approve (any such
  change is read under the contract's rules for later changes); none is
  load-bearing. D2: the proof's "the only fact used below" and its page
  description's "from the single fact" overstate what the proof uses, which
  also includes the single-orbit property, that 3u + 1 is even for odd u,
  injectivity of u -> 3u + 1 and nonzero elements; this card's How to verify
  sentence says the same. D4: the evidence docstring's item 5 claims more for
  its one mutant than it shows, since the duplicate-element guard rejects it
  before any map step is compared. D5: the two sweeps skip starts that
  exhaust the 1000-step budget without reporting how many. D6: docstring
  item 4 says surjectivity of Psi is checked directly, while the code leaves
  one inference unchecked. D7: `t_cycle_from` has no step cap, so a wrong
  map loops instead of failing. The grade's negligible item: the evidence
  index's description says "mutation checks" in the plural, and the program
  has one.
- [ ] Kernel-side bridge: a declaration identifying this claim's cycle
  encoding (finite sets) with the periodic-point encoding of
  [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]], so the two kernel
  statements chain -- recorded in the kernel note above, absent from this
  tree.

**Next:**

1. Mint the L1/L2 encoding-bridge declaration in the Lean corpus -- the one
   missing link the kernel note records.
