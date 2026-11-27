---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/void_grade
title: 'Grade: L610 Whole-Claim Refutation Review'
desc: |
  Earlier grade of the same review, made before report.md was filed, by a
  fresh-context grader (Claude Opus 5.5): VOID, because the record then held
  the reviewer's three legs and no report; no verdict recorded, no tier
  asserted and no defect found; it judged the assignment and the legs
  reusable. Its own check programs are not filed.
tags: []
sources: []
created: 2026-11-11T02:59:24Z
updated: 2026-11-11T02:59:24Z
---

# Grade: L610 Whole-Claim Refutation Review

## Grade

**VOID.** The reviewer's record contains no report. Without a report there is
no subject block, no independence section, no contract parts (a) to (e) and no
verdict. The report contract in `docs/verification.md` is "void if any part is
missing", and here every part is missing.

**Verdict on record: none.** The reviewer filed none of the three verdicts:
refutation-failed, refuted-as-stated, or proof defective; statement unresolved.
This grade records no verdict in the reviewer's place.

**Tier: none.** This grade asserts no tier, so there is no tier-1 acceptance.
It also finds no defect. L610's statement is neither refuted nor shown to have
a defective proof. A tier needs a valid review (section 7).

## Grader and independence

- **Role.** The grader, a fresh-context session (Claude Opus 5.5). I am not the
  author, the preparer or the reviewer. I received only this grading
  assignment.
- **Examination date.** 2026-11-11 (UTC).
- **What I read.** The assignment (`assignment.md` in the commissioning folder,
  not filed), the whole subject extraction, and everything in the reviewer's
  record (`review/` in the commissioning folder, not filed). I also listed the
  reviewer's scratch folder and read the head of one captured rerun log in it.
  I read `docs/verification.md` in full and `docs/anatomy.md` ("Evidence" and
  "Tiers") at the revision the assignment pins, and `wiki/standing.md` on the
  default branch for the eight rows listed in section 6 only.
- **Checking the cut.** To check the extraction against the pinned revision, I
  read the L610 card and evidence index only through programs that print
  comparison results, heading lines, front-matter key names (without values)
  and keyword counts. I did not read the card body, its standing text, its
  front-matter values or anything under `evidence/verify/`.
- **What I did not read.** No earlier review or grade of L610.

## The graded record

The record is the folder `review/` in the commissioning folder (not filed).
It is to be filed as
`wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/`.
It holds three programs, each with a captured output. Section 5 of the
assignment required a report at `review/report.md`, and there is none. I
checked the folder four times, the last at 2026-11-11T01:50Z, about 17 minutes
after its last write. No report file exists anywhere in the commissioning
folder (not filed).

## Subject

The subject is the frozen extraction prepared for the review, freeze date
2026-11-11 (files as they stood at 00:20:14Z). It holds these
repository-relative paths:

- `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md`: the `statement:`
  field, with sections 0 to 6 and their proofs.
- `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/{_index.md, main.py,
  resolve_recheck.py, two_run_sweep.py}`.
- The statement fields of L29, L328, L379 and L591 (premises) and of L579,
  L580, L595 and L597 (rows named in positioning sentences), plus their
  standing rows.

## 1. The assignment against the exclusions and items 1 to 7

The assignment passes. A fresh review can reuse it unchanged.

- **Item 1, charge.** It is a refutation charge, and it covers consequence and
  Scope sentences separately.
- **Item 2, consumed rows.** The statement, convention and consumed-row list
  are complete. Every ledger id cited in the statement field, the three
  programs and the evidence index is in Table A or Table B: L29, L328, L379,
  L579, L580, L591, L595 and L597. Its own id, L610, is the only other one. No
  consumed row is omitted.
- **Item 3, extraction.** The extraction is faithful. I recomputed every
  file's blob id and size at the pinned revision, and all agree with
  `MANIFEST.tsv`. Each kept line range reproduces the extracted bytes exactly.
  - Every premise extract runs from the `id:` line to the end of the
    `statement:` field: the next line in each card is the `status:` key.
  - The statement in the assignment equals lines 2 to 292 of the L610 extract.
  - The card has no proof page. Its tree holds only `_index.md` and
    `evidence/`. The body headings are Significance, How to verify, Current
    standing and Roadmap, so no Proof section was dropped.
  - The two evidence-index segments left out (lines 26 to 32 and 78 to 84)
    name `verify/`, reviews, grades and tiers. They contain no mathematical
    tokens, so the cut follows item 3.
- **Item 4, verbatim texts.** All seven blocks marked verbatim match
  `docs/verification.md`, `docs/anatomy.md` and `docs/approach_vetting.md` at
  the pinned revision.
- **Items 5 to 7.** The durable home and the standing check are stated. Item 7
  does not apply: this is a single claim in a first cycle.
- **Exclusions.** The assignment holds no author plans, motivating narrative,
  advocacy or sibling verdicts.
  - The Table B statement fields go beyond the premises. They are rows that
    consequence sentences consume, which item 2 lists and which reviewers need
    to audit those sentences.
  - The `resolve_recheck.py` docstring mentions "the gaps the earlier checks
    found". That is committed evidence code carrying no verdict, and the
    assignment lists it as outside the read set.

## 2. The report contract

| Contract part | In the record |
| --- | --- |
| Subject block (role, independence facts, frozen paths and date, scope and convention, reasoning, code location and rerun) | Missing. The three docstrings give audited paths, the date and rerun lines, but no subject block. |
| Independence section | Missing. |
| (a) Restatement | Missing. |
| (b) Checklist verdicts, item by item | Missing. |
| (c) Weakest steps re-derived | Missing. |
| (d) Strongest attack | Missing. Code shows which attacks were run, but no report says which was strongest or why it failed. |
| (e) Dependencies at verdict filing | Missing. |
| Verdict, written in full | Missing. |

The contract says that "agreement with an author's output" is not enough, and
that the record must "preserve the independent mathematical attacks and
reasoning". Programs alone do not supply parts (a) to (e). Missing parts
cannot be filled in from the code, from the author's evidence, or from my own
checks below.

## 3. The independence record

There is none, so I cannot rule on it. The code shows nothing that could only
have come from excluded material:

- Every input the legs use is in the subject.
- `evidence_notes_check.py` imports the author's programs from the extraction
  with bytecode writing disabled.
- The docstrings name only subject paths.

No exposure is disclosed and none is apparent. That is not an independence
record.

## 4. Rerun of the reviewer's code

I copied the three programs into `grade/rerun_review/` and ran each at nice 10.
All three exit 0, and each output matches the reviewer's `.out` file byte for
byte.

| Program | Result | What it covers |
| --- | --- | --- |
| `envelope_certificates.py` | 39/39 | Decimal.ln interval route, cross-checked by an exp series. (3.2) at gamma = 9.4e13 by 6000 boxes and the slope step. True coefficient 9.3618e13 at the top of the range. Failures at 7.5e13 and 9.35e13. Section 3(c) ratios at most 1 + 3.6e-12. Section 5 constants. eps exceeds 1.4e-8 from 1e102. The "universal" share floor in the `resolve_recheck.py` docstring does not follow from (5.2) at d = 10^(10^11). |
| `hop_bruteforce.py` | 10/10 | 571,775 distinct hops from seeds below 10^6, walked one T step at a time. (0.1) to (0.3), the run bound (attained on 293 hops), (1.2), h dividing the carry, the LTE face, L328 on the m = m' face. 20,000 random anchors below 2^256. The C→T lemma checked by filtering. |
| `evidence_notes_check.py` | 5/5 | The K/1000 control has teeth. The 695,100 hops are 860 distinct hops. The carry-sign control is the identity "mutated = source - 2", and the realized-hop control always fires, so neither has a failing input. |

The legs are sound and deterministic, and they use exact decisions. They
would be useful evidence for a report, but they are not one.

## 5. Rerun of the author's reproducibility notes

I ran the three programs verbatim from a copy in `grade/rerun_evidence/`, at
nice 10. All exit 0.

- `main.py`: 17 checks, as the index says.
- `two_run_sweep.py`: 100,554 seeds and 695,100 hops with m' ≤ 31, as stated.
- `resolve_recheck.py`: "36/36 certificates hold".

The `output/` JSON files are disposable and carry no weight.

## 6. My own tests of the attacks and weakest steps

`grade/grader_checks.py` runs these checks, and its output is in
`grade/grader_checks.out` (52/52, exit 0, about one second). It uses a third
route to the logarithms, distinct from the author's atanh series and the
reviewer's Decimal.ln and exp series:

- log y = Σ u^k/k with u = 1 - 1/y in [0, 1/2), summed in fixed-point integers
  with directed rounding and an explicit tail.
- The routine raises if it runs out of terms.
- Analytic anchors check it: log 1 = 0, 8/3 < e < 11/4,
  log 9/8 = 2 log 3 - 3 log 2, and 3^5 < 2^8. A planted error of 2^-100 in
  log 2 is caught.

What I re-derived and tested:

- **W1, the two-sided pinch (§2).** I re-derived both faces.
  - h = gcd(m, m') divides 2^g - 1, and a = b forces a = b = 1, that is
    m = m'.
  - On a ≠ b, (A.4) applies with r = d and s = A, both at least 1, to coprime
    odd a ≠ b. Its height is H(a, b) = log max(a, b) ≤ λ_M, since
    max(a, b) ≥ 3 > e^0.16. The coefficient bound comes from (1.2): from (0.1),
    2^A < 2·3^d·m.
  - On m = m', L328 with q = d gives log f > log 2 / (360 d^13.3).
  - Combined with log f < 2^g / (3^d m) and log m ≥ 0, this gives (2.2) and
    (2.3).
  - Both branches of (1.1) follow from (C.2) and (C.3) under the stated
    weakenings. Here m = 1 = 3^0 is on the dependent face.
  - The census in part G checks every exact display and the LTE face on all
    374 bounded-bank hops with odd m ≤ 255 and d ≤ 400. Each hop is replayed
    step by step on T. Largest d: 9 at M = 255, and 6 at M = 31.
- **W2, the closed form (3.1).** I re-derived the four envelope steps.
  - P(t) ≤ S and the second branch of G is at most S.
  - The archimedean term is at most Kλ·S, and the L328 face is at most 20S,
    which is at most Kλ·S².
  - So t log 3 < (A_2 λ log 2 + 1 + Kλ) S² ≤ 2λW·S².
  - The fixpoint lemma follows: u/(A + log u)² is increasing once
    A + log u > 2, and A + log c ≥ log 4 + 2 log(A + log c) when
    A + log c ≥ 21.
  - Part B certifies each constant inequality that this uses. The proof is
    universal in λ.
  - As a falsifier, part C checks λ from log 2 up to 10^30 (M = e^(10^30)),
    far past the reviewer's largest sample, M = 10^300 (λ about 691). At each λ the pinch fails at the floor of
    Psi_0, and the slope bound beyond it stays below log 3.
- **W3, the linear form (3.2) and its extremal sentences.** Part D gives a
  third certificate. R_M(t) is nondecreasing in t and in λ, so
  R(γλ)/λ ≤ R(γb, b)/a on each box [a, b].
  - 195 adaptive boxes close at γ = 9.4e13. The worst ratio is 1.032626e14,
    against γ log 3 = 1.032696e14.
  - The same certificate fails at 9.3e13, as a negative control.
  - The statement's own slope expression is 0.0278 < log 3.
  - The c ≥ 20 shape condition holds, since 14.3·(1 - log log 2) ≤ 20.
  - Checked in the claim's own units: the point comparison fails at 9.35e13
    and at 7.5e13. At M = 3 the integer depth t = 82,395,921,650,109, above
    the 7.5e13 line, is permitted.
  - Part E: §3(c) comes within a factor 2 at round 1, and Psi_8/t* - 1 is at
    most 3.6e-12 for M = 1, 3, 31, 10^6 and 10^100.
- **W4, the section 5 floor.** I re-derived the y ≤ d case:
  A < (1 + 8/5 + 1/log 2)·d < 6d and d + y/log 3 ≤ 2d. Summing the (C.2) and
  (C.3) caps gives g log 2 ≤ A_2 log 2·y·P² + 3 log 2 + log d. The y > d case
  and the final step log m ≥ y - log 2 also hold.
  - **A gap in the written proof, not a defect in the statement.** (5.3)
    follows from (5.2) through C ≤ (1 + eps)·K·log(6ed) only when Z ≥ 0. When
    Z < 0, the right side of (5.3) is below -log 2, by 3 log 2 ≤ 1 + log 6
    and 1/K < 10^-12. So (5.3) still holds, from log m ≥ 0. The statement's
    "Hence" skips this one-line case. Part F checks the inequalities, and 12
    sampled (d, λ') with Z < 0 give a negative right side.
  - The eps endpoints are 2.167e-9 at d = 1 and 1.3814e-8 at 10^100. The
    shape argument holds: L ≥ P, and d·P' ≥ 1/2 because log 2/log 3 ≤ 1.
  - eps exceeds 1.4e-8 at 10^110, so the range limit is real.
  - The threshold θ = e^9.6/log 2 lies in (21301, 21302), now confirmed by a
    third route. Also 100·A_2 = 22844.615 < 22845.
- **W5, the orbit consequence (§4) and the C→T lemma.** I re-derived both.
  On a divergent orbit, distinct hops have distinct source anchors, and
  x = 2^d m - 1 fixes (d, m). The counting gives (4.1), and d ≤ Psi_0 gives
  (4.2). The lemma's induction (a), its transfer (b), and the distinctness in
  (c) from L29(i) are complete. (4.1) needs divergence: the hop 1 → 1 repeats
  forever on the trivial cycle. The statement does scope (4.1) to divergent
  orbits.
- **Conditional exposure.** Every display that uses L591 is listed by name in
  §6 as a conditional on L591(A.4), (C.2) and (C.3). The unconditional parts,
  (0.1) to (0.3), (1.2), (2.3) and the C→T lemma, use only L328 (tier 1), L379
  (tier 1) and L29 (tier 1). Read under the contract's rule for explicit
  hypotheses, L591 at tier 0 would not fail part (e). It is still the
  reviewer's job to rule on this, and on whether the card's standing exposes
  the qualification. I did not read the card's standing.
- **Weaknesses in the author's evidence.** These do not bear on the statement,
  and a report should file them:
  - Two mutation controls cannot fail, as the reviewer's code shows. The
    carry-sign control is the identity "mutated = source - 2" under (0.1), and
    the realized-hop control is "ceiling = largest d - 1".
  - The phrase "all 695,100 hops" counts occurrences of only 860 distinct hops.
    No statistical inference is drawn from it.
  - The `resolve_recheck.py` docstring calls its share floor "universal", but
    it holds only for d ≤ 10^100. The evidence index already says so.

I found no counterexample and no defect in the conditional proof. **These
findings do not cure the void.** Under the contract a grader checks the
report, and agreement cannot supply missing attacks. My checks are recorded so
that a later grader can compare them against a complete report.

## 7. Dependency standing

I read `wiki/standing.md` on the default branch at 2026-11-11T01:42:07Z, after
a fetch.
Every row equals its frozen row.

| Row | Status | Tier |
| --- | --- | --- |
| L29 | proved | 1 |
| L328 | proved | 1 |
| L379 | proved | 1 |
| L579 | proved | 1 |
| L580 | proved | 0 |
| L591 | proved | 0 |
| L595 | proved | 0 |
| L597 | proved | 0 |

No row has a stale mark.

## 8. What the record warrants

- **The record warrants nothing.** It does not warrant tier 1, a refutation,
  or a finding that the proof is defective. L610's standing is unchanged by
  this review.
- **What a tier needs.** Under "Grading and claim standing", a tier needs a
  valid review. The assignment is sound and can be reused. The simplest path
  is a fresh reviewer with this assignment, whose report a grader distinct
  from author, preparer and reviewer then grades.
- **If the same reviewer finishes.** If the commission instead has the same
  reviewer complete `report.md`, that report must disclose anything it
  received after these legs were written. This grade carries verification
  content, so it must not reach any reviewer of L610 before that reviewer's
  verdict.
- **The legs are reusable.** The three programs in `review/` rerun cleanly and
  may be kept as legs of a completed record.

## Files

- `grade/grade.md`: this grade.
- `grade/grader_checks.py` and `grade/grader_checks.out`: my own checks, 52/52.
  - Rerun from `grade/` with
    `nice -n 10 python3 -B grader_checks.py rerun_evidence`.
  - Expected runtime is about a minute; it took about one second here.
- `grade/rerun_review/`: copies of the reviewer's three programs, with their
  rerun outputs (`*.rerun.out`, identical to the filed `.out` files) and
  timings.
- `grade/rerun_evidence/`: a verbatim copy of the author's three programs and
  the evidence index, with the rerun outputs `main.out`, `two_run_sweep.out`
  and `resolve_recheck.out`. Its `output/` folder is disposable.
