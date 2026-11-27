---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/void_grade
title: 'L715 Whole-Statement Fidelity Review: Grade'
desc: |
  The first grade of the L715 whole-statement fidelity review, made
  before the reviewer's report was filed, by a fresh-context session
  (Claude Opus 5.5): the assignment sound, the record holding no report,
  so grade VOID with no verdict and no tier warranted.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:54:09Z
---

# L715 Whole-Statement Fidelity Review: Grade

**Grade: VOID.** The reviewer's record contains no report, so every part of
the report contract is missing. The review carries no verdict: it says neither
that the Lean declaration renders the whole statement faithfully nor that it
does not. This grade warrants no tier for L715.

## Grader and independence

- **Role.** Grader of the blind whole-statement fidelity review of claim L715,
  commissioned under the tier law for tier 2 (`docs/anatomy.md` "Tiers").
- **Independence.** A fresh-context session (Claude Opus 5.5), working in
  isolation. It is not the author of L715 or of its Lean files, not the preparer
  of the assignment, and not the reviewer. It was given only its own grading
  assignment.
- **Read set.** The assignment; the frozen subject folder; the reviewer's
  record folder; `docs/verification.md` and `docs/anatomy.md` as committed on
  the default branch at 2026-11-11T00:13:33Z; and `wiki/standing.md` on the
  live default branch. To check the assignment it also read, through
  `git show` at the same revision, the card's `depends_on:` field, the L715
  row of `lean/Manifest.json`, and the `import` lines of the claim's Lean
  folder. It did not read any earlier review or grade of L715, the card's
  Standing, Status, History or Roadmap text, or the clean-gate record in the
  commission folder.
- **Date of examination:** 2026-11-11 (UTC).

## What was graded

- **Assignment:**
  `assignment.md` in the commissioning folder (not filed).
- **Frozen subject:** `subject/` in the commissioning folder (not filed),
  extracted from the default branch as committed at 2026-11-11T00:13:33Z. It
  holds the claim card extract
  `wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index.md`;
  the Lean modules
  `Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement`,
  `.Constants` and `.Proof`, and `Collatz.Core` with its four submodules; the
  toolchain files `lean/lean-toolchain`, `lean/lakefile.toml` and
  `lean/lake-manifest.json`; the L715 row of `lean/Manifest.json`
  (declarations `Collatz.L715.statement` and `Collatz.L715.claim`); and
  extracts of `library/mazur_2026_positive_density_log_time/section_8.md` and
  `library/mazur_2026_positive_density_log_time/mazur_2026_positive_density_log_time_v2_1.md`.
- **Reviewer's record:** `review/` in the commissioning folder (not filed).
  It holds no `report.md` and no other report file. It holds only
  `scratch/start_sha256.txt` and `scratch/end_sha256.txt`, two lists of
  SHA-256 values for the 16 subject files, written at about 01:14Z and 01:17Z
  on 2026-11-11. The assignment marks `review/scratch/` as temporary work that
  is not filed. The grader waited until about 01:29Z for a report; none
  appeared.

## 1. Assignment check

The assignment is sound. It can be reissued unchanged to a fresh reviewer.

| Requirement (`docs/verification.md` "Independence and the assignment") | Finding |
| --- | --- |
| Role, isolation, identification by role only | Present (Section 1). |
| Charge | Adversarial whole-statement fidelity charge, with the failure kinds named and the objects compared fixed (Section 2). It brings the "finite Section 8 arithmetic recipe" clause into the charge and supplies the recipe. Proof validity and truth are correctly left to the Lean build, the axiom audit and the clean gate. |
| Exact statement and convention | The `statement:` field is quoted verbatim. Its conventions sentence and `[map: C]` tag are identified as the convention. The two Scope paragraphs are identified. All three match the card at the pinned revision. |
| Ledger rows consumed | "None" is correct. The card's `depends_on:` is `[]` at the pinned revision and on the live default branch. The manifest row's `depends` is `[]`. An import scan of all 390 Lean files in the claim's folder finds only one corpus import from outside the folder: `Collatz.Core` (`check_imports.sh`). No assignment defect. |
| Exact subject | Every verbatim file equals the repository file at the pinned revision byte for byte. Every extract keeps exactly the repository lines that `MANIFEST.tsv` lists, and marks each omitted run (`check_subject.py`). The card extract carries none of the front matter, Standing, Status, History or Roadmap text. The statement's definitional closure inside the corpus is fully supplied: `Statement.lean`, `Constants.lean` and the Core files. Only Mathlib is left out, and it is pinned by the supplied toolchain files. |
| Complete audit checklist and report contract | Appendices A–D equal the cited line ranges of `docs/anatomy.md` and `docs/verification.md` at the pinned revision. The only differences are the two headings moved down one level and one joining sentence that introduces the Collatz-specific item (`check_appendices.py`). |
| Durable home and preservation | Present (Section 8). |
| Dependency standing at filing | Present (Section 9). |
| Batch leg, second cycle | Correctly marked not applicable. |
| Exclusions | The assignment contains no standing, tier, prior verdict, author advocacy or preparer opinion. Author comments in the supplied Lean files are flagged as prose that came with the frozen bytes, not as evidence. |

One minor observation, not a defect: the commission folder that holds
`review/` also holds a `clean_gate/` record, written during the review window.
The assignment forbids the reviewer to read anything in the parent folder
outside `subject/`. No exposure can be ruled on, because no report exists to
disclose or to test. A reissue would be cleaner if excluded records did not sit
beside the reviewer's working folder.

## 2. Report contract check

`docs/verification.md` "Report contract — void if any part is missing"
applies. No part exists.

| Contract part | Present? |
| --- | --- |
| Subject block (role, independence facts, frozen paths and date, claim scope and convention, independent reasoning) | No |
| Independence section | No |
| (a) Restatement | No |
| (b) Checklist verdicts (seven canonical modes, twelve named patterns, the 2-adic conjugacy item) | No |
| (c) Weakest steps | No |
| (d) Strongest attack | No |
| (e) Dependencies | No |
| Verdict | No |
| Retained independent code with rerun instructions | No. The only files are the two scratch hash lists. |

Under "Grading and claim standing", missing attacks cannot be cured by
agreement with the author. A void report warrants no tier.

## 3. Independence record

There is no independence section to grade. The scratch hash lists show one
fact only. The start list, the end list, and the subject's current SHA-256
values are identical for all 16 files. So the frozen subject did not change
between the two lists or since. The record cannot show what the reviewer read,
or whether any excluded communication or search exposure occurred. No
materiality ruling is needed, because there is no report whose content an
exposure could have shaped.

## 4. Reviewer's code, rerun

The reviewer left no code. The grader reran the only check the record
supports: it compared the two hash lists with the current subject. The result
was identical (`check_subject.out.txt`).

## 5. Attacks and weakest steps

There are no attacks or weakest steps to test. The grader read the subject
only far enough to confirm that the assignment gives a fresh reviewer what the
charge needs. That reading is not a review. It cannot cure the missing report
and carries no weight toward any tier. It found the following:

- The statement's literal `523 / 50` is an argument of `countBelow`, whose
  clock parameter has type `ℝ`. It is therefore elaborated as real division
  (10.46), not natural division (10). A fresh reviewer should still show this
  check.
- `Collatz.L715.claim` is declared with type `statement`, inside
  `namespace Collatz.L715` and outside `SourceAssembly`.
- One point stays open for the fresh reviewer, because the grader had no
  Mathlib copy at the pinned revision within its read rules. `Constants.lean`
  uses `Nat.nthRoot 6` for the recipe's floor of a sixth root, and `Nat.clog 2`
  for the recipe's ceiling of `log_2`. Their definitions at the pinned Mathlib
  revision should be confirmed to match.

## 6. Dependencies at filing

L715 consumes no claim. The card's `depends_on:` and the manifest row's
`depends` are both empty, at the pinned revision and on the live default
branch. On 2026-11-11 the live default branch was still the pinned commit. So
no dependency standing bears on this grade.

**Flag for the integrator.** The live `wiki/standing.md` lists L715 at tier 2.
This grade gives that tier no support. Per its assignment, the grader read no
other record for L715, so it cannot say whether another retained record
warrants that tier. The integrator should check this against the tier law as it
stands.

## 7. Tier consequence

**VOID: no tier is warranted by this review.** Under `docs/verification.md`
"Grading and claim standing", a tier assertion needs a valid review. The
assignment needs no repair; it should be reissued to a fresh reviewer and the
new report graded by a grader distinct from the author and that reviewer.

A PASS on such a review would not itself assert tier 2. It would warrant
tier 2 bound to the dated non-author clean-checkout Lean gate that a separate
record supplies, once that record is filed. That warrant would hold on this
condition: the gated tree carries the reviewed statement unchanged in meaning,
under the carry-forward rule of `docs/verification.md` "Exact subjects and
durable evidence". The reviewed statement is the declaration, every definition
it reaches, the manifest row and the card's `statement:` field, as committed
at 2026-11-11T00:13:33Z.

## 8. Checks and rerun instructions

The checks are in `grade/work/`, beside their outputs:

- `check_appendices.py`: compares assignment Appendices A–D with the cited
  lines of `docs/anatomy.md` and `docs/verification.md`. Output:
  `check_appendices.out.txt`. It would fail if any appendix line were added,
  dropped or changed.
- `check_subject.py`: compares each subject file with the pinned revision, as
  bytes (verbatim files) or as kept lines plus cut markers (extracts). It also
  compares the reviewer's start and end hash lists with the subject. Output:
  `check_subject.out.txt`. It would fail on any changed byte, unlisted line,
  unmarked cut or hash mismatch.
- `check_imports.sh`: lists every corpus import in the claim's Lean folder
  that comes from outside the folder. Output: `check_imports.out.txt`. It would
  fail by printing any import of another claim's module.

To rerun all three, start in the commissioning folder (not filed), with a
clone whose
`origin/main` has been fetched:

```shell
nice -n 10 sh grade/work/run_checks.sh <collatz-clone> "$PWD"
```

`run_checks.sh` resolves the pinned revision as the default-branch commit at
2026-11-11T00:13:33Z, with
`git rev-list -1 --first-parent --before='2026-11-11T00:13:34Z' origin/main`.
It reads the repository only through `git show`.
