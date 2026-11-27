---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/grade
title: 'L715 Whole-Statement Fidelity Grade'
desc: |
  Grade of the L715 whole-statement fidelity review by a separate
  fresh-context session (Claude Opus 5.5): filing, assignment, contract
  and independence checks, the exposure ruled immaterial, a Lean probe
  proving the statement equivalent to the prose with six failing
  mutations, and the clean gate checked against the audited tree; grade
  PASS, verdict faithful, tier 2 asserted bound to the clean gate of
  2026-11-11.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:54:09Z
---

# L715 Whole-Statement Fidelity Grade

**Grade: PASS.** The reviewer's report meets the whole report contract, the
assignment meets the exclusions and the contract, and the independence record
holds. The one exposure, a folder name, is immaterial (Section 4). The clean
gate covers the tree whose declaration the review audited (Section 8).
**I assert tier 2 for L715**, bound to that dated clean gate (Section 9).

## Grader

- **Role:** the grader of this whole-statement fidelity review, a
  fresh-context session (Claude Opus 5.5) working only from its grading
  assignment.
- **Independence:** I am not the author of L715 or its Lean files. I am not the
  preparer of the assignment, the reviewer, or the clean-gate runner. No earlier
  context of mine worked on L715.
- **Not read:** any earlier review or grade of L715, including the folder
  `grade_1_void_report_missing/` beside this one, and the card's Standing,
  Status, History and Roadmap text. To check the card's layout I
  printed only its frontmatter key names, its headings and its bold paragraph
  labels.
- **Date of grading:** 2026-11-11 (UTC).

## What was graded

Paths below are relative to the commissioning folder (not filed), unless
they are repository-relative.

- **Report:** `report.md` in this record folder. The commissioner filed it from
  the reviewer's returned text (Section 1). Also read: `review/filing_note.md`,
  `review/reviewer_return.json` and the reviewer's unfiled checksum lists in
  `review/scratch/`.
- **Assignment:** `assignment.md`.
- **Frozen subject:** `subject/`. These are extracts and copies of
  repository-relative paths on the default branch as committed at
  2026-11-11T00:13:33Z:
  - the card `wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index.md`
    (extract);
  - `lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean`,
    `Constants.lean` and `Proof.lean` (the last two in the same folder);
  - `lean/Collatz/Core.lean` and the four files in `lean/Collatz/Core/`;
  - the toolchain files `lean/lean-toolchain`, `lean/lakefile.toml` and
    `lean/lake-manifest.json`;
  - the L715 row of `lean/Manifest.json`, whose declarations are
    `Collatz.L715.statement` and `Collatz.L715.claim`;
  - `library/mazur_2026_positive_density_log_time/section_8.md` and
    `library/mazur_2026_positive_density_log_time/mazur_2026_positive_density_log_time_v2_1.md`
    (extracts).
- **Contract:** `docs/verification.md` and `docs/anatomy.md`, both as
  committed at the same time.
- **Live dependency standing:** `wiki/standing.md` on the default branch, read
  2026-11-11. The head of the default branch is the pinned revision itself.
- **Clean gate:** `clean_gate.md` in this record folder, with the captured
  log and the runner's wrapper (not filed).

## 1. Filing of report.md

`report.md` matches the reviewer's returned `summary` field exactly, from the
title line `# L715 Whole-Statement Fidelity Review` to the field's end, plus
one final newline (`check_subject.py`, last line of its output). The filing
leaves out only the text before that title. That text is a short summary of
the attacks, and it ends with the reviewer's own marker "FULL REPORT TEXT
(report.md could not be written; see problems)". Every attack it lists also
appears in the report.

**Ruling: the filing does not affect the record's validity.** The words are the
reviewer's own. The commissioner's step was a byte-exact copy, and the filing
note discloses it. The reviewer's `problems` field reports the refused write
the same way. The reviewer did not try to get around the refusal. No one but
the reviewer wrote anything in the report.

## 2. The assignment against the exclusions and the contract

- **Required content.** The assignment includes every part `docs/verification.md`
  "Independence and the assignment" requires, adapted to a fidelity charge:
  - an adversarial charge (Section 2);
  - the exact statement, its convention sentence and the Scope paragraphs
    (Section 3);
  - the consumed ledger rows (Section 5);
  - the subject with its pinned revision and the extraction path (Section 6);
  - the complete report contract and checklist (Section 7, Appendices B–C);
  - the durable home (Section 8);
  - dependency standing at filing (Section 9).

  No batch or second-cycle material applies, as the assignment says.

- **Appendices are verbatim** (`check_assignment_appendices.py`). The only
  differences from the cited lines of the pinned docs are the two headings moved
  down one level and one joining line the preparer added ("From the
  Collatz-specific section of the same page:"). The assignment's own note
  mentions only the headings. The joining line changes no rule, so this is
  immaterial.
- **The subject is exact** (`check_subject.py`). Each verbatim file equals its
  repository blob at the pinned revision. Each extract equals the kept
  repository lines, with preparer marker lines in place of the cuts. The folder
  holds no file that `MANIFEST.tsv` does not list, and every listed file is
  present.
- **The cut is right.** The card extract carries `id:`, `statement:`, `lean:`,
  `depends_on:` and the two Scope paragraphs. It leaves out the frontmatter
  `status:` and `tier:` and every other body paragraph. The card has no
  separately labelled Conventions paragraph: its labels are Area frame,
  Significance, Exact scope, Consequences and limits, Proof, Standing and
  Verification, then a Roadmap heading. The assignment withholds the proof page
  and the evidence. That is right for a fidelity charge: the charge excludes
  the proof's validity, which the Lean build, the axiom audit and the clean gate
  carry.
- **No consumed claim is omitted.** The card's `depends_on:` is `[]`. The
  manifest row's `depends` is `[]`. The clean gate's `audit --check` passed on
  this tree, so that row is the live one. Across all of the claim's Lean folder
  at the pinned revision, the only corpus import from outside the folder is
  `Collatz.Core`, and no file names another claim's namespace.
- **No excluded material was supplied.** The assignment carries no standing,
  review, grade, decision or clean-gate content. The Lean comments are author
  prose that came with the frozen bytes, and the assignment says so. The
  comments in `Proof.lean` and `Constants.lean` outline the proof route and
  mention a constants bridge. They are not private advocacy. My Lean probe
  (Section 6) establishes the constant correspondence independently, so no
  influence from them could carry the verdict.

## 3. The report contract, part by part

| Part | Finding |
| --- | --- |
| Subject block | Present. It gives role and independence facts: fresh context, isolation, model, no names. It gives repository-relative paths, the commit time 2026-11-11 00:13:33 UTC and the examination date. It names the Lean modules read, the three toolchain files and both manifest declarations. It states the exact scope and convention, and that the reasoning is mathematical with no code. |
| Independence | Present. It gives the separation, the allowed and the actually read material, the unchanged subject (sizes and start and end checksums) and the exposure (Section 4). |
| (a) Restatement | Present and correct. The prose: three clauses, with the count over 1 ≤ n ≤ X − 1, a clock of 10.46 ln n, k = 0 allowed, one step per application of C, and c and X0 fixed before X. The Lean side is unfolded to `Nat.count`, `Real.log`, `collatzC^[k]` and the closed constants. |
| (b) Checklist | All 20 items carry a verdict: the 7 canonical modes, the 12 named patterns and the Collatz 2-adic item. Each inapplicable item gives its reason. |
| (c) Weakest steps | Three steps, each re-derived: the integer sixth root and ceiling log; the truncated subtractions; the counting clause. One citation slip: the report names `Nat.pow_nthRoot_le`, but at the pinned Mathlib the lemma is `Nat.pow_nthRoot_le_iff`. The meaning stated is right (Section 6, P3). The report says it could not re-read Mathlib. |
| (d) Strongest attack | A silent swap of positional arguments in the constants, traced call site by call site through Sections 8.1 and 8.2. It failed. Six further attacks also failed: the map, imports, the claim's type, vacuity, quantifier order and hidden hypotheses. |
| (e) Dependencies | No claim consumed, with the basis given. It confirms the reached definitions are total and closed. |
| Verdict | Written in full: "the Lean declaration Collatz.L715.statement renders the whole statement faithfully", and "Collatz.L715.claim has exactly that statement as its type". |
| Computation and probes | No finding rests on computation, so no code is needed. Lean probes were optional, and the report gives its reason for running none. |
| Record hygiene | No commit, tree or blob id, no hash, no host path and no name of a person, agent, session or harness. No launch commands or transcripts. |

## 4. Independence record and exposure ruling

- **The subject stayed frozen.** The reviewer's start and end checksum lists in
  `review/scratch/` are identical. My recomputation of every subject file
  matches the end list. `check_subject.py` ties the same bytes to the pinned
  revision.
- **Exposure.** The reviewer reports one: listing the commission folder showed
  the name of the sibling folder `clean_gate/`, which it did not open. It also
  reports that its session held general organisation-wide working instructions
  with no claim content. Its `problems` field notes that its task text pointed
  at reading the repository. It followed the assignment and read none.
- **Materiality ruling: immaterial.** Under the content test, nothing in the
  report could only have come from that folder name. The name shows only that
  a clean-gate folder existed. It carries no result and no mathematics. The
  report relies on no gate. No attack or verdict takes its direction from it.
  The organisation-wide instructions carry no content about L715. The record's
  index page and the card's Standing paragraph must state this exposure and
  this ruling, as `docs/verification.md` "Exclusions" requires.

## 5. Rerun of the reviewer's code

The reviewer filed no code. Its reading is mathematical, which the contract
allows. Its only computations were subject checksums in unfiled `scratch/`, and
my recomputation agrees with them (Section 4). The report proposes three
one-line Lean checks for a grader. P2 of my probe runs them and gets the values
the report predicts: `Nat.nthRoot 6 64 = 2`, `Nat.nthRoot 6 63 = 1`,
`Nat.clog 2 5 = 3`, plus `Nat.clog 2 4 = 2` and `Nat.clog 2 1 = 0`.

## 6. My own tests of the attacks and weakest steps

`lean_probe/GradeProbe.lean` is my own Lean probe, written from the prose, the
Scope paragraphs and the Section 8 recipe. It compiles copies of the subject's
Core, Constants and Statement files.

- **Environment.** The toolchain `leanprover/lean4:v4.34.1` from the local
  toolchain store. Mathlib and its dependencies are prebuilt at exactly the
  revisions pinned in `lean/lake-manifest.json`. The script checks each
  revision and that each source tree is clean, and reads them only. No Collatz
  build product was used.

Every theorem below depends only on `propext`, `Classical.choice` and
`Quot.sound`.

- **P1, elaboration.** The clock in `sharpCountingBound` elaborates as
  `(523 / 50 : ℝ)`, so it is real division (10.46), not natural division (10).
  The other parts print as the report restates them.
- **P3, the floor root and the ceiling log.**
  `Nat.nthRoot 6 a = ⌊a^(1/6)⌋₊` holds for every natural `a`.
  `Nat.clog 2 u = ⌈log₂ u⌉₊` holds for every `u ≥ 1`. The recipe's `ℓ`
  arguments `F`, `21F` and `m` are positive.
- **P4, the subtractions.** `2u − ⌊19u/12⌋` never truncates. The natural
  `v − 78` equals the paper's `(v − 78)_+`.
- **P5, the constants.** I transcribed Section 8 symbol by symbol, with
  `(·)_+`, `t(u)`, `E` and `B` taken in ℤ as the paper reads them. Each quantity
  is a function of its free inputs (E*, L*, b, C). Each is proved equal to the
  corpus definition for every input, then specialised. The results are
  `Recipe.c = densityConstant` and `Recipe.X0 = cutoff`.
  - **Where the corpus form differs from the paper's,** each difference is an
    exact identity:
    - `2 C* 20^6409` against `2 (C* 20^6409)`;
    - `8^32768` against `8^(4·8192)`;
    - `21F` against `(0 + 21)F`;
    - `200 (ℓ(m) − 78)_+` against natural subtraction;
    - `t(u)` taken in ℕ;
    - `2^m` cast from ℕ to ℚ.
  - **Bindings.** These proofs confirm every binding the report's tables
    trace, including:
    - E* and L*;
    - the generation indices (N inside q and M, J inside B);
    - `(3u)/5` and `(2β)/3`;
    - b and C.
- **P6, the whole statement.** `statement_iff_prose` proves
  `Collatz.L715.statement ↔ proseStatement`. `proseStatement` is my own
  transcription of the `statement:` field:
  - `c > 0`;
  - `X0 > 0`;
  - for every natural `X ≥ X0`, the count of
    `n ∈ [1, X)` with `∃ k ∈ ℕ, k ≤ (523/50) ln n ∧ C^k(n) = 1` is at least
    `cX`;
  - `C` is written as the prose defines it, and the clock is the rational
    523/50.
- **P7, spot values.** The start 1 qualifies at time 0, as the Scope paragraph
  says. The start 0 never qualifies. The start 3 first reaches 1 at time 7.
- **Mutations.** `lean_probe/mutations/` holds six legs, and each must fail.
  Each changes one clause:
  - the clock to 262/25;
  - the upper end to n ≤ X;
  - the map to the shortcut map;
  - E* and L* swapped;
  - β(N_t) in place of β(N) inside q;
  - natural division in c.

  All six fail at the step that clause controls, so no leg passes whatever its
  input.

- **The claim's type.** `Proof.lean` cannot be built from the subject. The
  audit's claim-surface rule at the pinned revision (`lean/Audit/Main.lean`)
  rejects a `claim` whose type is not syntactically `.const
  Collatz.L715.statement`. Its refusal fixture `claim_type_mismatch` passed in
  the clean gate's self-test, and the audit passed on this tree. That confirms
  the report's name-resolution argument by machine.

**Weakest correspondence.** I agree with the report's choice of weakest steps.
The weakest clause I found is the paper's display (8.5), where the conversion
prints `\sqrt[6]{88\mathcal{M}C_N}`. The section's opening sentence defines
that glyph as the floor sixth root, `\sqrt[6]{u_N}=\lfloor u^{1/6}\rfloor`. The
library page, which the card links as "the Section 8 recipe", writes
`m = floor((88 M_bound C)^(1/6)) + 1` explicitly. The Lean follows it, and P3
shows that is the floor root. The rendering is faithful under either source.

**Scope consequence sentences.** These hold:

- Taking the least witness gives the equivalent least-hitting-time bound, by
  well-ordering.
- 1 qualifies at time 0 (P7).
- No mixing, seed or convergence hypothesis is left to the caller.
  `statement` is a closed proposition with no binders, and the audit admits no
  custom axiom.

## 7. Dependencies (e)

**No claim is consumed** (Section 2). `wiki/standing.md` on the default branch
therefore has no load-bearing row to check, and no `standing: stale` mark can
bear on the verdict. The definitions the statement reaches are total and closed:
recursion on ℕ, iterates with a fixed count, Mathlib's total functions and no
chosen witness. My probe compiles them from the subject and proves the P5
equalities by unfolding alone.

## 8. The clean gate

`check_clean_gate.py` reads `clean_gate/clean_gate_log.txt` and checks it
against the repository. Its findings:

- **It checked the tree the review audited.** The gated revision, its tree and
  its `lean/` subtree are those of the default branch as committed at
  2026-11-11T00:13:33Z, the same bytes as the frozen subject.
- **It is dated and ran after the artifacts landed:** 2026-11-11, from
  01:00:38Z to 01:15:30Z.
- **It ran from a worktree at that revision,** with no tracked changes before
  or after.
- **It re-executes rather than reading cached results.** `gate.sh --clean`
  archives the revision into a fresh directory and fetches only Mathlib's
  binary cache. It then builds, runs `lake exe audit --check` and reruns the
  self-test.
- **The log shows a full, clean pass:**
  - Core, `Constants`, `Statement` and `Proof` of L715 all built;
  - no `sorry` warning;
  - `audited 18101 constants in 624 modules, 55 claims, 0 compiler axioms:
    AUDIT PASS`;
  - all 19 refusal fixtures and the control passed;
  - exit 0.
- **The record's warning counts reproduce:** 661 in all, 275 in L715's modules.
- **No later change on the default branch:** no build input under `lean/` changed
  after the pinned revision.
- **Declarations and axioms:** `Collatz.L715.statement` and
  `Collatz.L715.claim`, with axioms `propext`, `Classical.choice` and
  `Quot.sound`. The gate reports no compiler axioms, so the card carries no
  `assumes: compiler`.
- **Runner:** the record states a non-author runner distinct from the reviewer
  and the grader. I did not run it.

**Filing hygiene, not validity.** The gate record and its log name the gated
commit and trees by their ids and give the repository's name. The log
and the run script also hold host paths, a launch command and a chronological
run log. When the record is filed:

- replace the ids with the commit's UTC time, 2026-11-11T00:13:33Z, under
  `AGENTS.md` convention 9 (Paths and dates, not hashes), and list that edit on
  the record's index page;
- keep the log and script as private run state, or reduce them, under the
  durable-record rule.

`review/reviewer_return.json` is the reviewer's returned message and holds host
paths. It is provenance for the filing, not report content. It belongs in
private run state or reduced form, not in the durable record.

## 9. Grade and tier assertion

**PASS** for L715. The review stands, with its verdict that the Lean
declaration `Collatz.L715.statement` faithfully renders the whole statement
and that `Collatz.L715.claim` has exactly that type.

**Tier assertion.** All four tier-law requirements are met:

- the declaration `Collatz.L715.claim` exists;
- it passes the axiom audit with `propext`, `Classical.choice` and `Quot.sound`
  only, and no compiler axioms;
- the fidelity audit is graded PASS here;
- the non-author clean-checkout gate is in order.

So, under `docs/anatomy.md` "Tiers", **I assert tier 2 for L715.** The warrant
is bound to the Lean tree that the dated clean gate checked: the default branch
as committed at 2026-11-11T00:13:33Z, gated 2026-11-11 from 01:00:38Z to
01:15:30Z, recorded at `clean_gate.md` in this record folder. It is keyed to the
build inputs under `lean/`. It carries forward only under the carry-forward
rule of `docs/verification.md` "Exact subjects and durable evidence". The
exposure ruling in Section 4 is part of this acceptance and must be stated
where Section 4 says.

## Check code and output

All checks are in this folder and run read-only against a clone of the
repository. Each script's header gives its exact rerun line. The pinned revision
is resolved from its UTC time with
`git rev-list -1 --first-parent --before='2026-11-11T00:13:34Z' origin/main`.

| Check | Output | What it checks |
| --- | --- | --- |
| `check_subject.py` | `check_subject_output.txt` | Subject bytes against the pinned revision, and `report.md` against the returned text |
| `check_assignment_appendices.py` | `check_assignment_appendices_output.txt` | Assignment appendices against the cited lines of the pinned docs |
| `check_clean_gate.py` | `check_clean_gate_output.txt` | Clean-gate coverage, re-execution and pass, and no later `lean/` change |
| `lean_probe/run_probe.sh` (`GradeProbe.lean`, `mutations/`) | `lean_probe/run_probe_output.txt` | P1–P7 and the six mutation legs. Rerun with the `.lake/packages` folder of any Lake checkout at the pinned dependency revisions. |
