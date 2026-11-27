---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/grade
title: 'Grade: L610 Whole-Claim Refutation Review'
desc: |
  Grade of the L610 refutation-charge whole-claim review of the statement
  frozen at 2026-11-11T00:20:14Z, by a fresh-context grader distinct from
  the author and the reviewer (Claude Opus 5.5): filing, assignment,
  contract and independence checks, reruns of the reviewer's legs and the
  author evidence, a third-route certificate leg with a backward hop census,
  and re-derivations; one grader exposure disclosed; grade PASS, verdict
  refutation-failed, the tier-1 acceptance, with the L591-dependent displays
  accepted only as an implication from L591 (A.4), (C.2) and (C.3), under
  three conditions.
tags: []
sources: []
created: 2026-11-11T02:59:24Z
updated: 2026-11-11T02:59:24Z
---

# Grade: L610 Whole-Claim Refutation Review

## Grader, subject and independence

- **Grader.** I am the grader of this review. I am distinct from the author, from
  the preparer of the assignment and from the reviewer. I am a fresh-context
  session (Claude Opus 5.5), isolated from the author and the reviewer. I worked
  only from the grading commission and the materials it names. I took no part in
  writing, preparing or reviewing L610.
- **Report graded.** `review/report.md`, with the reviewer's three legs and their
  outputs beside it. The commissioner will file it under
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/`.
- **Subject of the review.** The paths listed in `assignment.md` section 3, as
  frozen on 2026-11-11 (the files as they stood at 00:20:14Z), read through the
  extraction under `subject/` in the commissioning folder (not filed). These
  are L610's `statement:` field, its evidence index (cut) and three evidence
  programs, the statement fields of L29, L328, L379, L591, L579, L580, L595 and
  L597, and those rows of `wiki/standing.md`.
- **Date of examination.** 2026-11-11 (UTC).
- **What I read.**
  - `assignment.md`, every file under `subject/`, and every file under
    `review/`.
  - `docs/verification.md` and `docs/anatomy.md` at the pinned revision.
  - The rows of L29, L328, L379, L579, L580, L591, L595 and L597 in
    `wiki/standing.md` on the default branch, after a fetch.
  - To check the extraction, `assignment_check.py` loads each manifest path
    at the pinned revision with `git show` and compares only the kept line
    ranges. It prints no other text.
- **What I did not read.** I read no earlier review or grade of L610, including
  `grade_1_void_report_missing/`. I did not read anything under L610's
  `evidence/verify/`, L610's standing text or L610's row in the standing table.
- **Exposure, disclosed.**
  - The first run of `assignment_check.py` printed the two passages of the
    evidence index that the extraction omits (repository lines 26–32 and
    78–84). It also printed the first line after the statement field. I read
    them.
  - Lines 26–32 are the `verify/` entry. They say that a batch review found a
    pre-repair card refuted-as-stated, and that a record for the statement
    frozen on 2026-10-07 reads refutation-failed, PASS, tier 1, conditional on
    L591 (A.4) and (C.2).
  - Lines 78–84 say that the programs carry repairs for defects that record
    names F2 to F4.
  - The line after the statement field is the front-matter line
    `status: proved`.
  - I then changed the check so that it tests those passages without printing
    them.
  - This text reached only the grader, and only after the report was filed, so
    it does not touch the reviewer's independence. The contract does not
    require a blind grader: `docs/verification.md`, "Verifier quotations are
    claims", says "The grader or integrator, who are not blind".
  - By the content test, nothing in this grade could only have come from those
    lines. Every ruling below rests on a check filed in this folder or on a
    derivation written here. My tests followed the report's weakest steps and
    the statement's thinnest margins.
  - I disclose the exposure because the commission excluded earlier reviews and
    grades. If the commissioner treats that exclusion as binding, it may seek a
    second grade from this record.

## Grade

**PASS.** The verdict is **refutation-failed**. The report contract and the
independence record are met.

Under `docs/verification.md` ("Independence and the assignment": "For tier 1, a
PASS grade on a whole-claim review under a refutation charge, with the verdict
refutation-failed, is itself the acceptance"), this grade is the tier-1
acceptance of L610. The scope and conditions are in section 9.

## 1. How report.md was filed

The reviewer's environment refused its write of `report.md`. The commissioner
filed it from the reviewer's returned text. `filing_check.py` (16/16 PASS)
shows:

- `report.md` (34,143 bytes) is byte-identical to the text between the
  `===== BEGIN report.md =====` and `===== END report.md =====` lines of the
  `problems` field of `reviewer_return.json`, plus one final newline, as
  `filing_note.md` says. Nothing follows the END line.
- The six files the return lists are present in `review/`. The folder holds
  nothing else except `report.md`, `reviewer_return.json` and
  `filing_note.md`.
- The return's `verdict` field and the report's Verdict section both carry
  refutation-failed, written in full.

**Ruling: the filing does not affect the record's validity.** The report's
content is the reviewer's own text, unchanged, and the transcription is
disclosed and verifiable. The reviewer wrote the legs and their outputs itself.
The return's text before the report adds nothing the report lacks except the
fact of the refused write.

## 2. The assignment

`assignment_check.py` (58/58 PASS) and my reading give these results against
items 1–7 of "Independence and the assignment" and against the Exclusions.

- **Item 1, the charge.** It is present, and it quotes all three verdicts.
- **Item 2, statement, convention and consumed rows.**
  - Section 2.1 reproduces the statement byte for byte. It equals lines 2–292
    of the extracted card, which equal repository lines 15–305.
  - The convention is named.
  - Tables A and B list L379, L591, L328 and L29, and then L580, L579, L595 and
    L597. A search of the frozen statement field and of all three programs for
    ledger ids finds exactly these eight, plus L610 itself. No consumed row is
    omitted.
- **Item 3, the exact subject.**
  - Every extracted file equals the repository lines that `MANIFEST.tsv` says
    were kept at the pinned revision.
  - The two omitted evidence-index ranges are the `verify/` entry and a
    paragraph about an earlier `verify/` record. The kept lines name no
    `verify/` record.
  - The card lines outside the cut are front matter.
  - The extraction also carries the statement fields of the four Table B rows.
    These rows are not premises. Each is named in a positioning sentence, which
    the checklist makes a claim surface. Their statement fields are the context
    needed to audit those sentences, they carry no standing prose, and they are
    not excluded material. **I rule this within the cut, not an assignment
    defect.**
- **Item 4, the contract text.** The report contract, the verdict paragraphs,
  the audit checklist, the Collatz addition, the evidence contract and the
  `approach_vetting` passages are all verbatim at the stated lines. The two
  split ranges differ from the source only by the blank line placed between the
  pieces.
- **Items 5–7.** The durable home, the standing check and the batch and
  second-cycle note are present.
- **Exclusions.**
  - The assignment supplies no plans, memory, narrative, advocacy or sibling
    verdicts.
  - The frozen programs and the kept index mention "the plan", "the scout", "the
    earlier probe scripts and the independent audit scripts" and "the gaps the
    earlier checks found". The cut carries evidence programs verbatim, and the
    assignment lists these phrases as outside the read set. None of them carries
    the content of an earlier record.
  - The folder name `refutation_review_2/` shows only that an earlier review
    exists.
  - Neither point is material.

## 3. The report contract, part by part

- **Subject block: met.**
  - It gives the reviewer's role, fresh context, isolation and model.
  - It gives the frozen paths with date and time, and the claim scope and
    convention.
  - It locates the independent reasoning and code, with rerun instructions.
  - It copies no commit, tree or blob id and no hash; I searched the report and
    the legs. It names no person, agent, session or harness.
- **Independence section: met.**
  - It records the separation, the material read, the single standing read and
    the unchanged subject (manifest recomputed, no writes in `subject/`).
  - It records the exposure: none excluded, with the subject-internal phrases
    and the generic standing instructions disclosed.
  - I confirmed that the extracted evidence directory still holds only its
    four files after all reruns.
  - One trivial slip: "All 14 files of the extraction, including
    `MANIFEST.tsv`". The extraction holds 14 files plus `MANIFEST.tsv`. Not
    material.
- **(a) Restatement: met.** It keeps every quantifier and scope condition:
  every hop, every M, `M <= 10^100`, `1 <= d <= 10^100`, `m' <= M'` and
  `m != m'`. It keeps the convention: natural log, `lambda_M`, L591's
  constants, map T, L379 anchors and the plus lane. It separates the outright
  parts from the L591-conditional parts.
- **(b) Checklist verdicts: met.** Each of the seven canonical modes, the twelve
  named patterns and the Collatz 2-adic item has an explicit verdict.
  Inapplicable items are marked. Both disciplines are reported.
- **(c) Weakest steps: met.** Three steps are re-derived in the reviewer's own
  words: the two-face pinch with (1.1); (3.1) and (3.2); and (5.2)–(5.3). I
  checked each derivation (section 6) and found no error.
- **(d) Strongest attack: met.** The attack is on (3.2), in four prongs and by
  a route different from the author's. The report also gives an attack on the
  exposure of the conditional, and six further attacks.
- **(e) Dependencies: met.** It gives a live reading with its UTC time, each
  row's status and tier, and each row's role. It also gives the reading of
  L591 as an explicit antecedent and the alternative reading.
- **Retained code: met.**
  - The three legs are deterministic. They exit nonzero on failure. Their
    docstrings give the audited paths, date, rerun line and runtime.
  - Every decision compares `Fraction` values. In `envelope_certificates.py`
    these come from `Decimal` interval arithmetic with directed rounding, and
    from `Decimal.ln`, which is correctly rounded and is widened by one ulp. A
    rational exp series cross-checks it.
- **Minor inconsistency.** The report says three sentences carry imprecise
  wording, but its sentence audit lists four. The fourth is the L580/L579
  positioning sentence. Not material.

## 4. Independence record

The record is consistent. The report uses no fact that is absent from the
extraction, the assignment or the reviewer's own computation. The reviewer
treated L610's standing text as outside the read set and handed the standing
side of the exposure check to the grader. Under the contract that is the right
handling: "the reviewer's subject excludes the card's standing text". Section 9
carries that check forward.

## 5. Reruns

`rerun_check.py` (16/16 PASS):

- **Reviewer's legs.** All three were rerun verbatim from `review/`. Each exits
  0, and each output is byte-identical to its filed `.out` file:
  `envelope_certificates.py` 39/39, `hop_bruteforce.py` 10/10 and
  `evidence_notes_check.py` 5/5.
- **Author's programs.** All three were rerun with their stated lines on a
  temporary copy, which was then deleted:
  - `main.py` gives 17 checks, all PASS, and prints least gamma
    94000000000000.
  - `two_run_sweep.py` gives 100,554 seeds, 1,888,645 hops and 695,100 hops
    with `m' <= 31`, all PASS.
  - `resolve_recheck.py` gives 36/36.
  - These match the evidence index's notes.
- **Subject.** The extracted evidence directory is unchanged.

## 6. The grader's own tests

### 6.1 Computation

`grader_certificates.py` (45/45 PASS, about 15 seconds) uses a third
logarithm route. It sums the alternating Mercator series in fixed-point
integers with directed rounding. The author's drivers use an atanh series, and
the reviewer's leg uses `Decimal.ln`. Every value is an interval of `Fraction`
values. Its results:

- **Constants.**
  - `K ≈ 2.6168713e12`, `A_2 ≈ 228.446151` and `delta ≈ 0.03348708`.
  - `K/(A_2 log 2) ≈ 1.6526e10`, which is above `1.6e10`.
  - `100 A_2 ≈ 22844.615`, which is below 22845.
  - `10 - delta - log 21301 ≈ 3.6e-6 > 0`, so the threshold exceeds 21301.
  - `21300 + 1/log 3 <= 21301`.
- **Elementary steps and the fixpoint lemma.** All of the following are
  certified: the `8 t lambda` step, `1/log 2 + 1/log 3 < e`,
  `1 + lambda/log 3 <= 3 lambda`, the L328 face `<= 20 S`, `K log 2 >= 20`,
  `c_M >= e^11`, `A >= 10`, `v >= 21`, and `21 >= log 4 + 2 log 21`.
- **(3.1).** At M = 1, 3, 31, 10^6 and 10^100, and at `lambda = 1000 log 10`
  and `10^6 log 10`, the pinch fails at `floor(Psi_0)`. The slope beyond it is
  below `log 3`.
- **(3.2).** I used 1500 lambda-boxes with monotone pieces and kept both maxima
  of `R_M`. I certified, not assumed, that the two `1/lambda` pieces decrease.
  - The worst box gives `R/lambda <= 1.0286049e14`, against
    `gamma log 3 = 1.0326956e14` for `gamma = 9.4e13`.
  - The slope bound is `0.02784 < log 3`.
  - My copy of the card's single split comparison first closes at grid point
    188 × 5e11 = 9.4e13, and it fails at 7.5e13.
  - The envelope's crossover at `lambda = log 10^100` lies in
    [21556329192416083, 21556329192416084], so `t*/lambda ≈ 9.3618e13`.
  - At M = 3 the envelope certainly permits t = 88468071299607, which is above
    the `7.5e13 lambda` line.
  - Negative control: the same box test rejects `gamma = 9.35e13`.
- **Section 3(c).** I compared the refinement with a certified lower crossover
  at eight conductors from M = 1 to 10^100. It decreases every round and is
  within a factor 2 after round 1. After eight rounds the worst ratio is
  `1 + 3.587e-12`.
- **Section 5.**
  - `eps(1) ≈ 2.1674e-9` and `eps(10^100) ≈ 1.38139e-8`, both below
    `1.4e-8`.
  - The quasi-convexity conditions hold (`L >= P` and `P_u >= 1/2`).
  - `1.0000001 K/log 3 ≈ 2.38198e12`, which is at most `2.4e12`.
  - The tail constants hold.
  - E2 is confirmed: `eps(10^101) < 1.4e-8 < eps(10^102)`.
  - E1 is confirmed: at `log d = 10^11 log 10` and `lambda' = log 2`, the (5.2)
    floor gives at most `1.7615e-25 d` bits, while the docstring's share floor
    claims `2.6162e-24 d`.
- **Exact displays, by a backward census.** The census runs from the landing
  side. For every odd `m' <= 255` and every split `A = d' + g <= 90` with
  `3 | N`, where `N = m' 2^A - (2^g - 1)`, it builds the hop. This gives
  171,225 hops.
  - Each hop is replayed forward on T.
  - Every hop satisfies (0.1), `1 < f < 2`, the bit string (0.3), the run bound,
    (1.2) in source-only form, `h | 2^g - 1` and the (C.3) face.
  - The equal face, the power-of-3 face and the run bound's extreme case all
    occur.
  - Negative control: a (0.3) string with a zeros-run of length g is rejected
    on all 4110 control hops.

### 6.2 Re-derivations of the weakest steps

I re-derived each step from the frozen statement and the premise statements.

- **The two-face pinch.**
  - (0.1) gives `log f = A log 2 - d log 3 + log(m'/m)` and
    `0 < log f < (2^g - 1)/(3^d m)`, because `2^g` divides `3^d m - 1 >= 2`.
  - With `a = m/h` and `b = m'/h` coprime and odd, the case `a != b` is exactly
    L591(A.4) with `r = d` and `s = A >= 2`.
  - Because `max(a,b) >= 3` and `max(a,b) <= M`, `H(a,b) <= lambda_M`.
  - `m' 2^A < 2 · 3^d m` gives `A < 1 + d log_2 3 + log_2 M < B_M(d)`, which
    uses `3^5 < 2^8`.
  - The case `a = b` forces `m = m'`. L328 with `p = A` and `q = d` then gives
    `log f > log 2/(360 d^{13.3})`.
  - In (1.1), the (C.2) bracket decreases in `log H_m >= log 2`, and
    `log H_m <= lambda_M`. When `m = 3^r`, (C.3) gives
    `g <= 2 + log_2(d + r)` with `r <= lambda_M/log 3`.
  - M ≤ 2 leaves only `m = m' = 1`, which falls under (C.3) with `r = 0` and
    the L328 face.
- **(3.1).**
  - With `S = 11 + log lambda + log t`, each envelope term is at most a
    multiple of `S^2`, and `G log 2 <= A_2 lambda log 2 S^2 + S^2`. So
    `t < c(A + log t)^2`.
  - The fixpoint lemma follows because `u/(A + log u)^2` increases once
    `A + log u > 2`, and `v - 2 log v` increases for `v > 2`.
  - The strict `d < T` gives `d <= floor(T)`.
- **(3.2).**
  - The two decreasing pieces have the form `(c + a log lambda)/lambda`.
    Each decreases once `c + a log lambda > a`. The card's `c >= 20` suffices
    because `14.3(1 - log log 2) < 20`.
  - The upper right derivative of `R_M` is at most
    `2 A_2 lambda log 2 P(t)P'(t) + 1/t + 2 K lambda/(2t + ...) + 13.3/t`.
    Here `P' <= 1/t` on the log branch, and `P(t)/t` decreases.
  - The mean-value inequality for Dini derivatives then extends the point
    step to every `t >= gamma lambda`.
- **Section 3(c).**
  - Because `R_M` is nondecreasing, `d <= Psi_k` implies `d <= Psi_{k+1}`.
  - Continuity gives `R_M(t*) = t* log 3`, so every stage stays at least `t*`.
- **(5.2).**
  - When `y <= d`, `B <= 2d + 2 + d/log 2 <= 6d` for `d >= 1`.
  - On the power-of-3 face, `g log 2 <= 2 log 2 + log d + log(1 + 1/log 3)`,
    which is below `3 log 2 + log d` because `log 1.9102 < log 2`.
  - The reduced height is at most `y + lambda'`.
  - When `y > d`, the claim is automatic, because `C > log 3`.
  - Finally, `log m >= y - log 2` covers `m = 1`.
- **Section 4.** Distinct hops on one orbit have distinct source anchors. By the
  C→T lemma and L29(i), these anchor values are pairwise distinct on a
  divergent orbit. So (4.1) counts at most `ceil(M/2)` odd values of `m` times
  `Psi_0(M)` values of `d`. Each step of the C→T lemma follows directly from
  the two maps' definitions.

### 6.3 Attacks of my own, all failed

- **Is any L591-dependent conclusion presented as unconditional?** No. Section
  6 "Import exposure" lists every dependent display by number and asserts only
  (0.1)–(0.3), (1.2), (2.3) and the C→T lemma outright. Statements such as "for
  every source", "every bounded-bank hop" and "every stage is a theorem" stand
  inside that frame. The statement's standing quotations ("L591 is proved tier
  0, read live at its row"; "(L328, tier 1, read live)") match the live
  ledger.
- **Does `Psi_0` as a floor break the refinement or the count?** No. The count
  needs only `d <= Psi_0`, and the refinement is a valid implication even if a
  stage did not decrease. At every tested conductor each stage does decrease.
- **Is the factor-2 claim of section 3(c) sound?** `main.py` gates it against
  an upper bound on the crossover, which is the wrong direction (E4). Against
  a certified lower crossover the claim holds, by the reviewer's leg and by
  mine.
- **Does (5.3) need its range?** Yes, and the statement states it: the bound
  fails from `d = 10^102`. Both endpoint values and both monotonicity facts are
  certified.

## 7. What the record warrants on the reviewer's findings

The reviewer found no counterexample, no invalid step and no unproved
load-bearing step in the statement or its proof. I agree.

- **Wording points (four sentences).**
  - Section 3(c) says "the largest t". The set is open, so the supremum is
    meant.
  - The section 5 cap is attributed to (C.2) alone. On `m = 3^r` the cap
    follows from (C.3), which is also in the antecedent.
  - L595(4) is said to use "the same fixpoint". Its crossover is linear against
    the first power of the log; L610's is linear against its square.
  - The marginal content against L580 and L579 is, read together, effectivity
    plus a gap-free form.

  None of these changes a truth value. A fix would edit the `statement:` field
  and so would create a new frozen subject. I do not require one.

- **Evidence-side findings E1–E6: confirmed.**
  - My leg confirms E1 and E2, and the rerun confirms E3.
  - I confirmed E4 and E6 by reading. `main.py` runs in about 35 seconds and
    states no runtime.
  - For E5 one correction is needed. The eight `probe_*` certificates in
    `resolve_recheck.py` can fail. They are legs outside L610's scope, not
    decoration. The other E5 legs are decoration as the report says.
  - No sentence of the statement rests on any of these. Section 3(c)'s factor-2
    sentence and (5.3)'s range are soundly certified within the evidence and
    the review record. **No checklist failure mode lies in the claim, so
    demotion does not apply.**
- **Recommended corrections outside the statement field.** These are not
  conditions of this acceptance. Under "Grading and claim standing", a change
  made exactly as specified here and disclosed on the card leaves the
  acceptance in force. Each changes text only, never a check.
  1. In the `resolve_recheck.py` docstring, item N2, replace "for every d" with
     "for every 1 <= d <= 1e100" (E2).
  2. In the `resolve_recheck.py` docstring, item N3, replace "the share-floor
     UNIVERSAL threshold: for ALL lambda' >= log2 and ALL
     d >= 1e15*(lambda'+1)*log(6ed)" with "the share-floor threshold: for ALL
     lambda' >= log2 and ALL d <= 1e100 with d >= 1e15*(lambda'+1)*log(6ed)"
     (E1).
  3. In the `main.py` docstring, item B, replace "with certified relative error
     below 2e-8 for every d <= 1e100" with "with certified relative error below
     2e-8 at d = 1e100 (resolve_recheck.py's endpoint and monotonicity
     certificates extend 1.4e-8 to every 1 <= d <= 1e100)". Also add the
     expected runtime of `main.py` (E4, E6).
  4. In `evidence/_index.md`, after "on all 695,100 hops with `m' <= 31`", add
     "(695,100 occurrences of 860 distinct hops)" (E3). Also add: "`main.py`'s
     factor-2 gate for §3(c) compares with an upper bound on the crossover, so
     it does not certify that sentence; the legs under
     `verify/refutation_review_2/` certify it against a certified lower
     crossover" (E4).

## 8. Dependencies at grading

Live `wiki/standing.md` on the default branch, read 2026-11-11T02:00:22Z
after a fetch. I printed these eight rows only. Each is identical to its
frozen row and to the reviewer's read at 01:23:40Z, and none carries a stale
mark.

| Row  | Status, tier | Role                                                             |
| ---- | ------------ | ---------------------------------------------------------------- |
| L29  | proved, 1    | L29(i), load-bearing for distinctness and escape (C→T, (4.1))    |
| L328 | proved, 1    | load-bearing on the `m = m'` face, (2.3)                         |
| L379 | proved, 1    | anchor convention and THEOREM U, (0.1)                           |
| L591 | proved, 0    | (A.4), (C.2), (C.3): the statement's explicit antecedent         |
| L579 | proved, 1    | positioning only                                                 |
| L580 | proved, 0    | positioning only                                                 |
| L595 | proved, 0    | positioning only                                                 |
| L597 | proved, 0    | positioning only                                                 |

**Ruling on the reading of (e): L591 is read as the explicit antecedent.**

- L610's own statement field, section 6 "Import exposure, stated as an explicit
  conditional", names L591(A.4), (C.2) and (C.3) as the antecedent of each
  dependent display, by number. It asserts only the L591-free parts outright.
- The contract says: "An explicit hypothesis of a conditional statement is
  assumed, not certified: the audit can warrant the implication while leaving
  its antecedent unresolved."
- The load-bearing premises that are not antecedents are L29, L328 and L379.
  All three stand at tier 1 with no stale mark.
- L579, L580, L595 and L597 are named only in positioning sentences, so they
  are not (e) citations.
- (e) is satisfied.

## 9. Acceptance

This PASS grade, with the verdict refutation-failed, is the tier-1 acceptance
of L610 under `docs/verification.md`. The verdict-bearing content of the report
is:

> **refutation-failed.** The statement field of L610 survives the commissioned
> attacks under the full contract. […] Outright: the exact displays
> (0.1)-(0.3) and (1.2), the equal-face bound (2.3) (on L328, tier 1), and the
> C->T transfer lemma (on L29, tier 1). As stated, an explicit conditional: the
> implication from L591(A.4), (C.2) and (C.3), as filed, to (1.1), the
> two-sided pinch, (2.2), (3.1)-(3.2) with the section 3(c) refinement,
> (4.1)-(4.2), (5.2)-(5.3) and the section 5 log-d-free cap. The antecedent
> stands at tier 0 and remains unresolved. The audit does not certify it.

The acceptance also covers the statement's numeric, consequence and
positioning sentences, as the report's sentence audit and section 7 above rule
on them. It excludes the sentences that rest on material outside the read set:
"the post-tape obstruction class", "the door's no-go 1", "the near-critical
staircase harness", the killed-lanes names outside the subject, and "the
scout's prior-art verdict". Those sentences are not decided.

**Conditions.**

1. **The conditional scope must be exposed.** The tier is of the frozen
   statement. Its L591-dependent displays hold as an implication from L591(A.4),
   (C.2) and (C.3) as filed, and that antecedent is at tier 0 and unresolved.
   - The card's Standing paragraph, and every place that carries L610's tier,
     must state this scope.
   - Neither the reviewer nor I read the card's standing text. The integrator
     therefore checks it against this grade and the report. That check includes
     every sentence that characterizes this review or grade. The integrator
     reconciles the standing text in the same change that records the tier.
   - The acceptance takes effect only once that exposure is in place.
   - Consumers must carry the L591 antecedent until L591 itself stands at tier
     1 or higher.
2. **The dependency reading.** The acceptance rests on L29, L328 and L379 at
   tier 1 with no stale mark, as read at 2026-11-11T02:00:22Z. If at
   integration any of those live rows differs, the acceptance is not in force
   until a grader rules on the new reading.
3. **Promotion order: none required.** L29, L328 and L379 already stand at tier
   1. L591 is an antecedent, not a premise to promote first. There is no
   batch-internal citation. A later promotion of L591 changes nothing in this
   acceptance; consumers would then compose the two records.

**Notes for integration (not conditions).**

- The statement field quotes live standing: "L591 is proved tier 0, read live at
  its row" and "(L328, tier 1, read live)". These quotations are correct now. If
  those rows change, the card's standing should record the change. Editing the
  statement field would create a new frozen subject.
- Section 4's "L580's visit-once step … is retroactively covered" is true as
  mathematics. This acceptance does not change L580's standing or its record.

## 10. Filing directions

- File `review/report.md`, the three legs and their `.out` files as
  `evidence/verify/refutation_review_2/`.
- Do not file `reviewer_return.json` there. It is the reviewer's returned
  message, and `verify/` holds no message transcripts (`docs/anatomy.md`,
  "Evidence"). This grade records that `report.md` matches it byte for byte,
  apart from the final newline.
- File `filing_note.md` as the record of how `report.md` was written, but
  name the commissioner by role only and drop the name in parentheses.
  `docs/verification.md` allows identity edits of this kind in place, listed
  on the record's index page.
- This folder holds `grade.md` and four legs, each with its output beside it.
  `grader_certificates.py` is self-contained. The other three read the
  2026-11-11 workspace layout (`assignment.md`, `subject/`, `review/`), and
  `assignment_check.py` also reads the repository at the pinned revision. Once
  filed without those inputs, they are historical legs dated 2026-11-11, and
  their outputs here record what they found.

## Files

| File                                                         | What it checks                                                                                                                         | Result                 |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| `filing_check.py` / `filing_check.out`                       | `report.md` against the reviewer's returned text; the folder's contents                                                                | 16/16 PASS             |
| `assignment_check.py` / `assignment_check.out`               | verbatim contract quotations; the statement reproduction; the extraction against the repository; the cut                               | 58/58 PASS             |
| `rerun_check.py` / `rerun_check.out`                         | the reviewer's legs rerun byte for byte; the author's three programs against their stated lines                                         | 16/16 PASS             |
| `grader_certificates.py` / `grader_certificates.out`         | the third-route numeric certificates and the backward hop census                                                                        | 45/45 PASS             |

Rerun each from this folder with `nice -n 10 python3 -I <file>`;
`rerun_check.py` lowers itself to nice 10.
