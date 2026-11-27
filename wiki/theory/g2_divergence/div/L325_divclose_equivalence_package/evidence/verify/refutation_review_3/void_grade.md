---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/void_grade
title: 'L325 Grade: Refutation-Charge Whole-Claim Review'
desc: |
  Earlier grade of the same review record, made before report.md
  was filed, by a fresh-context session (Claude Opus 5.5): grade
  VOID, no report present, no verdict and no tier; it also checked
  the assignment and the extraction, reran the reviewer's programs
  and recorded its own checks, which are not filed.
tags: []
sources: []
created: 2026-11-11T02:56:00Z
updated: 2026-11-11T02:56:00Z
---

# L325 Grade: Refutation-Charge Whole-Claim Review

***

## Grade

**VOID.** The record has no report. `review/report.md` does not exist, and no
other file in `review/` carries any part of the report contract. The contract
section of `docs/verification.md` is titled "void if any part is missing", and
here every part is missing.

**Verdict:** none. The record carries neither **refutation-failed** nor
**refuted-as-stated**, nor **proof defective; statement unresolved**. No tier is
asserted. This grade is not a tier-1 acceptance, and it leaves the standing and
tier of L325 as they were.

## Grader

- **Role.** Grader of this review. I am distinct from the author, the preparer
  and the reviewer. I am a fresh-context session (Claude Opus 5.5), given only
  the grading assignment.
- **What I read.** The assignment (`assignment.md`), every file of the frozen
  extraction (`subject/`), and every file of the reviewer's record (`review/`,
  including `review/scratch/`). I also read `docs/verification.md` and
  `docs/anatomy.md` at the pinned revision with `git show`. My fidelity check
  also read `docs/approach_vetting.md` there. Finally, I read the live rows of
  L63, L92, L326 and L683 in `wiki/standing.md` on the default branch.
- **What I did not read.** No earlier review or grade of L325, and no standing
  text of the L325 card. That includes the three standing remarks the cut
  withheld and L325's own standing row. My integrity check read the full L325
  card and proof blobs at the pin, but only to compare them with the
  extraction. It printed only booleans and byte counts, so no withheld text
  reached me.
- **Examination date.** 2026-11-11 (UTC), 01:30Z to 01:45Z. Local timestamps
  in `review/` were converted to UTC.

## The record graded

The record is `review/`, which will be filed as
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/`.
At 2026-11-11T01:39:46Z it held these files (last-modified times in UTC):

| File | Modified | Content |
| --- | --- | --- |
| `rerun_sealed.py` | 01:19:07Z | runner for the frozen `main.py` with an import-closure audit |
| `independent_check.py` | 01:23:54Z | independent legs A-G and the anchors |
| `independent_check.output.txt` | 01:23:57Z | 28/28 checks pass |
| `author_evidence_rerun.output.txt` | 01:25:19Z | 8/8 pass in quick and full modes |
| `scratch/probe_ln.py`, `scratch/run2.txt` | 01:23-01:24Z | scratch work, not filed |

Nothing was written after 01:25:19Z. There is no report and no other prose.

## Assignment check

The assignment is sound. It contains no excluded material that bears on the
grade.

- **Items 1-7.** Item 1 (the refutation charge), item 2 (the statement,
  convention and cited rows), item 3 (the subject, with paths, pinned revision,
  freeze time and extraction path), item 4 (the whole contract and checklist),
  item 5 (the durable home) and item 6 (how to read standing) are all present.
  Item 7 is correctly marked as not applicable: this is one claim, not a batch,
  and not a second cycle.
- **Quotations.** `checks/assignment_fidelity.py` found all 12 quoted blocks
  verbatim in the pinned pages or in the frozen statement field. The report
  contract, the audit checklist and the anatomy Evidence section are each
  quoted whole. One block ("Verdict words") joins two paragraphs of "Grading
  and claim standing" in source order and drops the three paragraphs between
  them without marking the gap. It changes no wording, so this is harmless.
- **Extraction fidelity.** `checks/subject_integrity.py` checked all 26
  whole-file rows (`main.py` and the 25 `tools` modules) against the pinned
  blobs, and they match. The five statement fields match the pin. The four
  standing rows are verbatim. The cut withheld one paragraph of 636 bytes from
  `_proof.md`. It lies wholly between "QED (c)" and the "(e)" heading, so no
  proof step was removed. The cut also withheld one wrapped link row from
  `evidence/_index.md`, and that row points to `verify/`.
- **Cited rows.** The frozen claim files contain exactly these ids: L325, L63,
  L92, L326, L683, and `l528` inside a folder name. The assignment lists all
  four foreign rows, so no consumed row is omitted.
- **Exclusions.** The assignment contains no author advocacy, no account of why
  the claim should hold, no verdicts and no attack routes. It does reveal that
  earlier review records exist: the description of the withheld proof
  paragraph says so, and the filing name `refutation_review_3` implies it. It
  gives none of their content or verdicts. My ruling is that this disclosure
  carries no mathematical content and is immaterial.
- **Rerun environment.** The frozen `tools` package imports `wiki.core.format`,
  which the extraction does not hold. Under the stated interpreter, that import
  resolves to the installed `wiki` package in the interpreter's
  site-packages. It does not come from the extraction or from the live
  checkout (see `checks/closure_audit.output.txt`). The assignment's statement
  that the environment supplies the third-party packages is therefore accurate.

## Report contract check

Every part the contract requires is missing:

| Contract part | Present? |
| --- | --- |
| Subject block: role and independence facts, frozen paths and freeze date, claim scope and convention, reasoning, code location and rerun lines | no |
| Independence section: separation, material allowed and read, frozen subject unchanged, any exposure | no |
| (a) Restatement | no |
| (b) Checklist verdicts, item by item, including 2-adic conjugacy misuse | no |
| (c) Weakest steps, re-derived | no |
| (d) Strongest attack and why it failed, or the defect and its witness | no |
| (e) Dependencies, with the live standing reading and its UTC time | no |
| Verdict word | no |

The legs in `review/` cannot stand in for the report. They record no
mathematical attack in prose, no checklist verdicts and no dependency ruling.
They also contain no verdict. "A conclusion needs more than agreement with an
author's output", and the independence record does not exist, so a reader
cannot tell what the reviewer read or whether any exposure occurred. The legs
themselves show no sign of excluded content: they cite only the subject paths
and the mathematics. That absence cannot replace the record.

Since there is no verdict, the reviewer found no defect that this grade could
record.

## Reruns

### The reviewer's code

I made byte-identical copies of the reviewer's two programs (checked with
`cmp`) and ran them inside `grade/rerun/` at nice 10.

- `independent_check.py` (stdlib `python3 -I -B`, 2.7 s) passes 28/28. Its
  output is byte-identical to the reviewer's `independent_check.output.txt`.
- `rerun_sealed.py` (the repository interpreter, on a byte-identical copy of
  the extraction verified with `diff -r`) passes 8/8 in quick and full modes,
  and its import closure stays inside the extraction. Its output is
  byte-identical to the reviewer's `author_evidence_rerun.output.txt`.

I read the legs and they are sound:

- The log enclosures are certified, and the series routine raises when its cap
  is exhausted.
- The anchors check the code against values derived by hand.
- Leg C uses the claim's own units and can fail at 17/5 and at 31/10.
- Leg E2 tests both sides of the boundary, though by the ledger identity it is
  algebraically the same test as E1.
- Leg F1 is a witness about how $x_{s_0}$ is read, on a non-divergent orbit.
  It does not refute the statement.

Under the stated interpreter, the stub that `rerun_sealed.py` installs for
`wiki.core.format` was not needed, but it does no harm. My run without the stub
gives the same result.

### The author's evidence

On a byte-identical copy of the extraction (removed after the runs, because
its manifest carries private ids), the assignment's rerun lines were run
verbatim (`checks/closure_audit.output.txt`):

- `tools` resolves to the frozen copy.
- `--quick` passes 8/8 in 0.15 s, and the full run passes 8/8 in 0.70 s. The
  docstring says about 0.3 s and about 1 s, which is consistent.
- All 25 extraction modules load from the extraction. Every other module comes
  from the interpreter's own paths, and none comes from the live checkout.
- The evidence index says "both modes cover every check". That is true: both
  modes run all 8 checks, and quick mode only shrinks the sweep in check 1.

Two coverage notes for the next review. Neither is a defect:

- **Check 4** tests the polynomial identity
  $t - t^2/2 - (5/6)t = t(1-3t)/6$ and its sign on a grid. It can fail only if
  the constant 5/6 is wrong. It does not test $\ln(1+t) \ge t - t^2/2$ or the
  bracket on orbit data. The evidence index describes it accurately.
- **Check 5.** The docstring says "on each reference orbit prefix", but the
  code tests one prefix per seed: the orbit down to 1.

## Grader's own attacks and weakest steps

These are my independent tests, kept with their code and output in `checks/`.
They do not replace a review and carry no tier. **No reviewer of L325 should
receive this section before filing a verdict.**

I found no counterexample to the frozen statement and no gap in the proof of
clauses (a), (b), (c) and (e). Three items need a ruling in any valid report.
The first is the most consequential.

### 1. The Scope paragraph's composition sentence rests on a tier-0 row

The sentence is "L683 supplies its floor hypothesis, so the forward composition
gives the tame-face exclusion." The proof of the statement field does not
consume L683, because (e) takes the floor as an explicit hypothesis. But this
Scope sentence presents the composed conclusion as delivered, and that
conclusion rests on L683, which is tier 0 in the live ledger.

If the sentence is a claim surface of L325 ("Consequence sentences are claim
surfaces"), part (e) fails for it. A tier-1 acceptance would then have to
exclude the composed exclusion from its warrant, so that the card states the
exclusion stands at L683's tier.

The same reading applies to context sentences that rest on L326 (tier 0):

- the Conventions sentence "L326 cuts that log rate by a further 1/3";
- the Remark's exponent $O(p^{1/9})$.

Neither is used by any clause's proof. With L63 alone (tier 1) the Remark
still gets polynomial size $O(p^{1/6})$.

### 2. The symbol x means two things in (e)

The preamble defines $x_j$ as odd points. Clause (e) uses $x_{s_0}$ and $x_k$
as T-clock values. The proof of (e) uses the T-clock reading, and under that
reading the parenthetical holds strictly. `checks/grade_checks.py` K2 tested
it on 241,888 windows with 885,054 tame cases (starts n <= 300, segments with
pairwise distinct values).

Under the odd-point reading of $x_{s_0}$, the bound fails in 71,092 of those
cases. The first failure is n = 2, s_0 = 0, k = 1, W = -1, and the reviewer's
F1 gives n = 12, s_0 = 0, k = 1, W = 0. All of these segments are
non-divergent, so neither reading is refuted.

A valid report should rule on whether this is a fidelity issue in the
statement. Any repair of the `statement:` field would be a new subject.

### 3. What "exact two-sided constants" means

The constants 3 and 18/5 are valid. 3 is the infimum, and it is never
attained. 18/5 is not sharp.

K1 shows this by a route neither the author nor the reviewer uses. $\ln(1+t)$
lies above its chord on [0, 1/3], so
$S_p \le \ln P_p / \ln(4/3)$. Then $1/\ln(4/3) < 18/5$ is certified as
$(4/3)^{18} > e^5$ in exact integers.

On the claim's own class, no odd point equals 1, so the supremum of
$S_p/\ln P_p$ is at most $1/(3 \ln(10/9))$, which is certified to lie in
(3.16, 3.17). If "exact" means "explicit", the sentence is true. If it means
"sharp", the upper constant fails. I read it as "explicit", since the statement
never says sharp, best or attained. A valid report should state its reading.

### Steps re-derived without finding a gap

- **(a).** The pigeonhole argument holds whether $x_k$ means odd points or
  T-values.
- **(b).** $2^{v} x_j = 3x_{j-1} + 1 \equiv 1 \pmod 3$ and
  $2 \equiv -1 \pmod 3$ give $x_j \equiv (-1)^{v_{j-1}}$. Every T-value after
  the first odd time is also not divisible by 3.
- **(I1) and (I2).** Both telescope as written. L92 is frame agreement only,
  not a premise.
- **(c).** The dyadic bracket holds, and it is strict on the left when the sum
  is finite.
- **(e).** The window ledger holds, and "below" is strict because
  $P_{\mathrm{win}} < P_\infty$ on an orbit with infinitely many odd steps.
  The "Contrapositive" sentence is the contrapositive of the per-orbit form,
  not of the universal form, but the proof proves the per-orbit form (it uses
  the floor only on the fixed orbit), so the sentence is proved.
- **Conventions arithmetic (K3).** $(18/5)(1/2 + (1/6)\ln p) = 9/5 + (3/5)\ln p$.
  The L326 rates, 1/9 and 2/5, are 2/3 of the L63-based rates, 1/6 and 3/5.

### Dependency reading

Read at 2026-11-11T01:30:44Z from `wiki/standing.md` on the default branch,
after a fetch. Each row is identical to its frozen row:

```text
| L63 | [quantified drift floor](theory/wall/drift/L63_quantified_drift_floor/_index.md) | wall | proved | 1 |  |
| L92 | [renormalized value identity](theory/spine_potential/L92_renormalized_value_identity/_index.md) | spine_potential | proved | 0 | `Collatz.L92.claim` |
| L326 | [mod3 sieved packing cap](theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md) | g2_divergence | proved | 0 | `Collatz.L326.claim` |
| L683 | [garcia tal floor](theory/spine_potential/L683_garcia_tal_floor/_index.md) | spine_potential | proved | 0 | `Collatz.L683.claim` |
```

## What the record warrants and how to repair it

The record warrants no verdict and no tier. A tier-1 acceptance for L325 needs
a report that meets the full contract. There are two ways to get one:

- **The same reviewer completes `review/report.md`.** This works only if the
  reviewer's context is still isolated. The reviewer may be told only that the
  report is missing and must be filed under the contract. That message carries
  no mathematical content, so it is allowed. The reviewer must not receive this
  grade.
- **A fresh reviewer runs the same assignment.** The assignment needs no
  repair.

Either way, the repaired report needs a fresh grade.

## Files and rerun lines

All programs run at nice 10, are deterministic and exit nonzero on failure.

- `rerun/independent_check.py` and `rerun/rerun_sealed.py`: byte-identical
  copies of the reviewer's programs.
  - `rerun/independent_check.rerun.output.txt` and
    `rerun/independent_check.rerun.time.txt`: rerun output and timing.
  - `rerun/author_evidence_sealed.rerun.output.txt`: sealed rerun output.
  - Rerun lines: `python3 -I -B independent_check.py` and
    `<repo>/.venv/bin/python -B rerun_sealed.py <subject_root> [--quick]`.
- `checks/subject_integrity.py`: checks the extraction against the pin, and
  lists the ledger ids in the frozen claim files.
  - Rerun line: `python3 -I -B subject_integrity.py <subject_root> <repo> <pinned revision>`.
- `checks/assignment_fidelity.py`: checks that every quoted block in the
  assignment is verbatim.
  - Rerun line: `python3 -I -B assignment_fidelity.py <assignment.md> <subject_root> <repo> <pinned revision>`.
- `checks/closure_audit.py`: runs the assignment's rerun line with nothing
  stubbed and audits the import closure. Its output file also holds the
  verbatim rerun lines and their timings.
  - Rerun line: `<repo>/.venv/bin/python -B closure_audit.py <subject_root> [--quick]`.
- `checks/grade_checks.py`: legs K0-K3 above. It uses the standard library and
  runs in about 1 s.
  - Rerun line: `python3 -I -B grade_checks.py`.
- Each program in `checks/` has its output beside it as `<name>.output.txt`.

`<pinned revision>` is the private commissioning revision named in the
assignment. This record does not copy it.
