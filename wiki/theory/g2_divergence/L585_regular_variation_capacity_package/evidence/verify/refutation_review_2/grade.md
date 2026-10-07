---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/grade
title: Grade of the second L585 refutation-charge whole-claim review
desc: |
  Grade by a separately spawned fresh-context grader (Claude Opus 5.5) of
  the 2026-10-07 L585 refutation-charge review: assignment, contract and
  independence checks, verbatim filing confirmed, source-card exposure
  ruled immaterial, the tail-card convention resolved as definitional,
  evidence and reviewer legs rerun, 2a-2d re-derived. Grade PASS; tier 1
  asserted for the statement as frozen on 2026-10-07, with filing
  conditions.
tags: []
sources: []
created: 2026-10-07T21:33:34Z
updated: 2026-10-07T21:33:34Z
---

# Grade of the second L585 refutation-charge whole-claim review

***

- **Grader:** a separately spawned fresh-context session, Claude Opus 5.5,
  given only this grading assignment. It is distinct from the author of L585
  and from the reviewer, did not take part in constructing the subject or the
  report, and delegated nothing.
- **Report graded:**
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/report.md`
  (reviewer: fresh-context session, Claude Opus 5.5; verdict
  **refutation-failed** on clauses 2a-2d, five findings, none refuting the
  statement). Independent legs in the same folder: `leg_antichains.py`,
  `leg_sign.py`, `leg_resolvent.py`, the runner `run.py` and its output
  `output.txt`.
- **Filing facts.** The harness did not let the reviewer write report files,
  so the reviewer returned the report's full text and the commissioner filed
  it verbatim as the report above on 2026-10-07 at 21:28 UTC, before this
  grade. I compared the filed file with the reviewer's returned text kept
  outside the repository; the two are byte-identical. The legs and
  `output.txt` were written by the reviewer into the record folder during the
  review.
- **Subject:** the `statement:` field of
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_index.md`
  with its in-statement map convention,
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_proof.md`,
  the evidence program `evidence/main.py` and `evidence/util/`
  (`feasibility_check.py`, `resolvent_assertion.py`, `rv_check.py`,
  `sharpness_check.py`) under the same folder, and the library source
  `library/bingham_goldie_teugels_regular_variation/_index.md` with its pages
  `theorem_1_2_1.md`, `theorem_1_5_6.md` and the held preview PDF; frozen on
  2026-10-07, the proof as updated at 2026-10-07T21:00:07Z. Premise rows
  consumed, as the commissioner derived them: none. The card's Standing,
  Status, History and Roadmap, its tier, the evidence index and every earlier
  review or grade are outside the subject.
- **Law read first:** `docs/verification.md` whole and `docs/anatomy.md`
  section "Tiers".
- **Grading date:** 2026-10-07 (UTC).
- **Grade: PASS.** **Tier 1 asserted** for the statement as frozen on
  2026-10-07, under the readings in section 5 and the filing conditions in
  section 7.

## 1. Assignment check

The assignment carries the seven parts that "Independence and the
assignment" requires: the refutation charge (1); the whole statement field
with its convention and a derived premise list (2); the exact subject by
path and freeze date, with the commissioner's extraction (3); the whole
contract (4); the durable home `evidence/verify/refutation_review_2/` (5);
the dependency reading at filing (6); and a single claim on a fresh blind
cycle (7).

- **Extraction.** I compared the extraction's statement section with the card's
  `statement:` field and its proof section with `_proof.md`; both agree line
  for line apart from blank lines. The extraction carries no Standing,
  Status, History, Roadmap or tier text of the card.
- **Premise list.** I derived the consumed rows from the frozen bytes: the
  statement and proof name no `L<id>`, and the card's `depends_on` is empty.
  The evidence names L538 once, in a docstring of `sharpness_check.py`
  describing context; nothing in the statement or proof consumes it. "None"
  is correct for ledger rows. The convention's "pinned tail card" is
  resolved in section 4 (Finding 1).
- **Cycle.** An earlier review of a pre-repair subject is retained under
  `evidence/verify/`. This cycle was commissioned blind, without the
  earlier cycle's attacks, and the tier asserted here rests on this review
  alone, not on a reliability argument across cycles. The second-cycle
  disjointness requirement of "Independent routes and repeated review"
  therefore does not apply, and no batch reproduction leg is required. The
  reviewer's legs are nonetheless structurally different from the author's
  (section 3).
- **Assignment defect: the source-card cut.** Item 3 of the contract applies
  the extraction cut to a source card: its standing, acceptance and
  review-report sentences do not travel. The commissioner named the whole
  library `_index.md` and its two theorem pages. Their "Hooks" and "Use"
  paragraphs carry excluded text: L585 is "tier 1, standing stale"; L585's
  earlier verification report and L586's component report record "The only
  imported results are BGT Theorems 1.2.1 and 1.5.6(i)"; the
  integer-indexed extension is unstated on the consumer pages and is a
  reason for L585's stale standing; and the tail lead carries the floor at
  tier 0. The reviewer disclosed this exposure in full. It is ruled on in
  section 2.

## 2. Independence check and exposure ruling

The report's Independence section records a fresh context with only the
assignment, no author plans or sibling verdicts, no part in the subject, no
broad search, the read set, an unchanged subject (proof compared with the
extraction), evidence runs writing only to ignored scratch, and the two
exposures. The `_index.md` stub that appeared in the record folder during the
review is automatic tooling output and carries no content.

**Ruling on the source-card exposure: immaterial.** By the content test of
"Independence and the assignment":

1. Nothing in the report could only have come from the exposed text. The one
   attack direction it touches, integer-indexed weights (weakest step 3), is
   raised by the frozen proof itself in section 1, which reads an integer
   weight through an extension and names BGT section 1.9 as not held. The
   reviewer's treatment goes beyond both texts: the identity
   y_x = floor(2x/3) at gated x, and a dyadic-block divergence argument for
   rho < 1 that needs only the pointwise limit at lambda = 1/2. Neither
   appears in the exposed text. The report's list of imported results
   (Theorems 1.2.1 and 1.5.6(i)) is read directly off the frozen proof, which
   cites exactly those two, and the reviewer checked both against the page
   images.
2. Neither the direction of an attack nor the strength of the charge
   followed the exposure. The report attacks every clause, files five
   findings against the proof, the statement surface and the harness, and
   refutes one proof sentence (Finding 2). Knowing the prior tier did not
   produce agreement, and knowing the stale mark did not narrow the attack to
   the stale reason.

**Ruling on the evidence docstrings: immaterial and in subject.** The labels
"tier 0, author-recorded", "N8(b)" and "the repaired N9" sit in the evidence
code, which the cut carries. They name items of the source lead and the
author's own repair; they state no verdict of any review, and nothing in the
report depends on them.

**Ruling on the verbatim filing.** A report written in the blind cycle and
returned as text, then filed byte-for-byte by the commissioner, meets the
contract. The contract fixes what the report must contain and that it be
preserved in the durable home; it does not require the reviewer to perform
the file write. The filing added no content and occurred after the verdict,
so it fed nothing into the blind review. The byte comparison above confirms
the filed text is the returned text. The report's statements about its own
record also hold: `output.txt` equals a fresh run of `run.py` (section 3).

## 3. Contract check and reruns

| Part | Present | Where |
| --- | --- | --- |
| Subject block: role and independence facts, frozen paths and date, scope and convention, code location and rerun line | yes | "Subject" |
| Independence: separation, read set, subject unchanged, exposures | yes | "Independence" |
| (a) Restatement with quantifiers, scope and convention | yes | "(a) Restatement"; makes explicit rho = 1 in 2b and c(root) > 0 in 2d |
| (b) Checklist: seven canonical modes, eleven named patterns, the Collatz 2-adic item, neighbouring disciplines | yes | "(b) Checklist verdicts"; inapplicable modes marked |
| (c) Weakest steps, up to three, re-derived | yes | witness crossing; Theorem R sufficiency on infinite P; integer weights |
| (d) Strongest attack | yes | the 2b fence, perturbed oscillation eps = 1/4 |
| (e) Dependencies with the reading used | yes | no consumed row; BGT imports checked on print; tail-card material disclosed |
| Verdict in full | yes | **refutation-failed** |

No part is missing. Verdict words are written in full throughout.

**Author evidence rerun** (worktree `.venv` Python, outputs to a scratch
directory): `evidence/main.py --output-dir <scratch>` printed `rv`,
`sharpness`, `feasibility` and `resolvent_n9_repair` PASS and
`L585 ALL EVIDENCE LEGS PASSED`, exit 0, about 25 s;
`python -O evidence/main.py --quick --output-dir <scratch>` likewise PASS,
exit 0. The feasibility log prints S(root) = 316/243 with antichain depths
[2, 4, 4, 4, 5, 5], the proxy's 46-node antichain of mass
5344744/4782969, and the caterpillar's first indicator failure at j = 11.
I confirmed Finding 5: `feasibility_check.py` contains none of 316/243,
5344744/4782969 or the count 46 as a checked value; T6 and T7 check only
"> 1" and agreement with their own dynamic program.

**Reviewer legs rerun** from copies in scratch, so the filed record was not
touched: `run.py` exited 0 with `ALL REVIEWER LEGS PASSED` in under two
seconds, and its output is identical to the filed `output.txt`. The legs
raise on failure and assert the pinned values: leg A enumerates all 2^18
subsets of the level-counts family (maximum 316/243, one maximizer); leg B
gives the 46-node proxy antichain and a dual supermeasure certifying it
maximal; leg C gives a dual supermeasure for the infinite caterpillar at
gamma = 15/8; leg D runs 200 random Theorem R trials; legs E-G use
outward-rounded 256-bit interval arithmetic for F'(1), K(21/5), K(1) and the
eps = 1/4 lower bound; legs I-L check preimages, mass conservation, the
resolvent identity and a mutation. The routes differ from the author's: the
author certifies |H|/2 > C through an atanh logarithm and computes antichain
suprema by dynamic programming; the reviewer evaluates K at explicit phases
and uses brute-force enumeration and dual certificates.

**BGT print.** I read PDF pages 28 and 47 of the held preview (printed
pages 6 and 25). Theorem 1.2.1 and Theorem 1.5.6(i)-(iii) read as the report
and the library pages state. Page 25 also states that every normalised slowly
varying function is in the Zygmund class, which supports 2b's
"normalized/Zygmund".

## 4. Findings, as assessed by the grader

1. **Unnamed "pinned tail card": resolved, not an omitted consumed row.** The
   page the convention means is the research lead
   `wiki/research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/_index.md`.
   It defines the binary level-j tube tree, the "minimal node-gauge axioms"
   (tube contents c >= 0 with sum over Ch(u) of c(v) <= lambda c(u) and
   c(root) < infinity, in its "minimal counting core" paragraph), and the
   level-uniformity clause m_j = inf over P_j of c >= c(root)(lambda/2^theta)^j,
   and its `sources:` cite the same BGT DOI. These coincide with the
   definitions `_proof.md` section 4 restates. The statement's normalization
   by c(root) fixes c(root) > 0, which the reviewer showed is required. The
   lead is not a ledger row, and the statement uses it only for definitions,
   which are well-defined without any unproved assertion. It is
   definitional material under part (e), not a dependency. The reviewer
   verified 2d under exactly these definitions, so the review covers the
   convention as written.
2. **Proof sentence "The local-ratio hypothesis is necessary for this
   conclusion" (`_proof.md` section 2): confirmed false for the strict
   sign.** For eps = 1/4 the coefficient satisfies
   K(theta) >= (9/8)log(3/2) - (5/8)log 2 > 0, since 3^9 > 2^14; my own sweep
   gives min K = 0.0826. So R_w > 2 eventually although delta(2x)/delta(x)
   oscillates. The statement's own fence claims only that normalized
   slow variation does not imply the conclusion, which the eps = 1/2 witness
   proves. This is a proof-text defect off the statement; condition 2
   repairs it.
3. **2c's "by 2a" omits positive indices: confirmed, statement true.** 2a
   covers rho >= 0. A regularly varying w of positive index
   (w = x^(sigma) L, sigma > 0) satisfies w(x) >= C x^(sigma - eta) by
   Theorem 1.5.6(i) with eta < sigma, so it is not summable; a resolvent
   weight is summable, so it is not regularly varying of any index. The
   consequence sentence holds with this one line, which uses only the import
   2a already cites. Condition 2 adds it to the proof.
4. **Implicit hypotheses in 2b: confirmed, wording only.** The leading 2 and
   the word "boundary" fix rho = 1; for rho != 1 the expansion is false. The
   witness's summability needs a > 1, which the proof states and the card
   already discloses as carried by "pinned". The tier is asserted under these
   readings (section 5).
5. **Pinned finite values printed, not asserted, by the author's evidence:
   confirmed.** The record's independent legs A and B assert all three
   values, so the statement's pinned numbers rest on a check that can fail.
   Hardening `feasibility_check.py` is recommended, not required.

A minor slip in the report, immaterial: weakest step 3 says y_x/x lies in
[3/5, 2/3] "for x >= 2"; at x = 2 it is 1/2, and the bound holds for gated
x >= 5. Only the eventual range enters the UCT.

## 5. Re-derivations by the grader

- **2a.** For rho < 1, Theorem 1.5.6(i) at y = X gives
  L(x) >= (L(X) X^eta / A) x^(-eta) for x >= X, so w(n) >= C n^(-(rho+eta))
  with rho + eta < 1 and the series diverges. For rho >= 1,
  R_w(x) = 2^(-rho) L(2x)/L(x) + (x/y_x)^rho L(y_x)/L(x), with x/y_x -> 3/2
  and y_x/x in a compact subset of (0, infinity) for gated x >= 5, so the UCT
  gives R_w -> F(rho) = 2^(-rho) + (3/2)^rho. F(0) = F(1) = 2, F'' > 0 and
  F'(1) = (1/2)log(27/16) > 0, so F >= 2 on [1, infinity) and no eventual
  bound R_w <= 2 - eps holds. The integer reading: the reviewer's dyadic-block
  argument (blocks [2^k N, 2^(k+1) N), minimum at least q^k m_0 with
  2^(-1) < q < 2^(-rho), block sums at least N m_0) is correct, and
  y_x = floor(2x/3) at x = 3k + 2, so § 1.9 is not needed under either
  reading.
- **2b.** log L(cx)/L(x) = -integral from 0 to log c of delta(x e^s) ds,
  exactly, and local ratio regularity gives -delta(x) log c + o(delta(x))
  uniformly on [2/3, 2]. The fixed-2/3 proxy is
  (1/2)(1 - delta log 2) + (3/2)(1 + delta log(3/2)) + o(delta)
  = 2 + delta C + o(delta), C = (3/2)log(3/2) - (1/2)log 2 = 0.26162 > 0.
  Since delta > 0, L decreases, and y_x < 2x/3 gives
  w(y_x) > (2x/3)^(-1) L(2x/3), so R_w exceeds the proxy and R_w > 2
  eventually; the actual-minus-proxy term is O(1/x). For the witness I
  computed H = (3/2) integral over [-B, 0] of e^(4is) ds - (1/2) integral over
  [0, A] of e^(4is) ds directly: |H|/2 = 0.35800 > C, K(4.2) = -0.0961700565
  and K(1) = 0.6180914604, matching leg F. With delta(x e^s) =
  (a/t)(1 + O(1/t))(1 + (1/2)cos(theta + 4s)), R_w - 2 =
  (a/t) K(theta) + O(1/t^2) + O(1/x), and 1/x = o(1/t). The phase
  theta = 4 log x + phi moves by about 4/x per integer, so each phase window
  holds infinitely many gated integers. Both signs occur along infinite
  subsequences. The witness is smooth and normalized (delta -> 0), so it is
  Zygmund; the oscillating part of the integral of delta(u)/u converges, so
  L ~ C'(log x)^(-a) and x^(-1)L is summable exactly for a > 1.
- **2c.** The shortcut map sends n to n/2 or (3n+1)/2, so the preimages of x
  are 2x and, exactly when x == 2 (mod 3), the odd (2x - 1)/3. P conserves
  l^1 mass on nonnegative sequences (Tonelli), so
  ||w|| = ||mu|| lambda/(lambda - 1), w >= mu > 0, and
  Pw = sum over k of lambda^(-k) P^(k+1) mu = lambda(w - mu) <= lambda w.
  At gated x, (Pw)(x) = w(2x) + w(y_x), so R_w <= lambda = 2 - (2 - lambda).
  With Finding 3's line, no resolvent weight is regularly varying.
- **2d.** Necessity: m(u) = c(u)/(c(root) lambda^|u|) is a supermeasure with
  m(root) = 1 and m >= gamma^(-|u|) on P; replacing the deepest members of a
  finite antichain by their parent never decreases mass, so every finite
  antichain has mass at most 1. No ancestor-closure is used. Sufficiency: S(u)
  is at most gamma^|u|, since every antichain below u is an antichain of P;
  ancestor-closure makes S(u) = max(1, gamma^(-1) sum over children in P of
  S(v)); then c(u) = (lambda/gamma)^|u| S(u) on P, zero off P, satisfies
  sum over Ch(u) of c <= lambda c(u) and the floor, with c(root) = 1. Empty P
  is met by c(root) = 1 and zero elsewhere. The equivalence holds for one
  lambda, for all lambda, and with the antichain bound. Consequences: level
  slices are antichains; the depths [2, 4, 4, 4, 5, 5] give
  (2/3)^2 + 3(2/3)^4 + 2(2/3)^5 = 316/243; level counts 1, 1, 2, 3, 5, 6 lie
  below (3/2)^j; the caterpillar's indicator product 2^(j-1) satisfies
  16^10 <= 2 * 15^10 and 16^11 > 2 * 15^11, so it fails from j = 11, while its
  dual supermeasure (8/7 on the spine, (8/7 + 1)/(15/8) = 8/7, root value 1)
  certifies feasibility at gamma = 15/8.

The reviewer's verdict **refutation-failed** is warranted: no clause of 2a-2d
is false, every load-bearing step is proved in the proof or in the report's
re-derivations, and the two proof-text gaps have the one-line repairs above.

**Readings under which the tier is asserted.** Clause 2b is the index-one
case w = x^(-1) L, and its witness is summable for a > 1. Clause 2d uses the
node-gauge axioms and level-uniformity clause as restated in `_proof.md`
section 4 and on the tail lead named in Finding 1, with c(root) > 0. An
integer weight in 2a is either the restriction of x^(-rho) L(x) with L
slowly varying on [X, infinity), or a regularly varying sequence; the clause
holds under both.

## 6. Dependency reading at grading

The frozen statement and proof consume no ledger row, so no standing row
bears on the verdict, and part (e) is met. The external imports are BGT
Theorem 1.2.1 and Theorem 1.5.6(i), checked on the printed pages. The tail
lead is definitional material, not a dependency (Finding 1). This acceptance
is the independent re-verification of the whole repaired proof that the
card's stale paragraph awaits: the integer-weight step is now stated in proof
section 1 and was re-derived under both readings, and the "lower direction"
of Theorem 1.5.6(i) is its y = X instance, which the proof names.

## 7. Grade, tier and filing conditions

**Grade: PASS.** The report meets every part of the contract; its
independence stands under the rulings in section 2; the assignment defect in
the source-card cut is ruled immaterial; and the verdict is
**refutation-failed**.

**Tier asserted: 1**, for the statement field of L585 as frozen on
2026-10-07, under the readings in section 5. Under "Grading and claim
standing", this PASS on a refutation-charge whole-claim review is the tier-1
acceptance; the card records the tier citing this grade and asserts none of
its own.

Filing conditions:

1. **Exposure on the record.** The record's index page,
   `evidence/verify/refutation_review_2/_index.md`, and the card's Standing
   paragraph state the exposure (the commissioned library pages carried
   L585's tier and stale mark and sentences recounting L585's earlier
   verification report; the evidence docstrings carry author item labels) and
   this grade's ruling that it is immaterial. The index page lists
   `report.md`, `grade.md`, the three legs, `run.py` and `output.txt` with
   real descriptions in place of the stub.
2. **Proof corrections, confined to `_proof.md`, made exactly as follows
   and disclosed on the card as the place where the current text differs from
   the reviewed text.** In section 2 replace "The local-ratio hypothesis is
   necessary for this conclusion." with "The local-ratio hypothesis cannot be
   replaced by normalized slow variation alone." In section 3, after "Clause
   2a excludes regular variation.", add "A regularly varying weight of
   positive index is not summable, since Theorem 1.5.6(i) bounds it below by
   a positive power of x." Made this way, these edits leave the acceptance in
   force. Any change to the `statement:` field makes a new frozen subject
   with no tier from this grade.
3. **Scope on the card.** The card's Standing states the readings of
   section 5 (index one in 2b, a > 1 for the witness, c(root) > 0 and the
   section 4 definitions in 2d), and names the "pinned tail card" by its path
   in Standing prose, outside the statement field.
4. **Attribution.** The card names the reviewer (fresh-context session,
   Claude Opus 5.5) and this grader (separately spawned fresh-context session,
   Claude Opus 5.5) by role and model, cites this grade and the report by
   path with the date 2026-10-07, and writes **refutation-failed** in full.
   Standing prose about the earlier record and the stale mark is reconciled
   in the same change.

Recommendation, not a condition: make `evidence/util/feasibility_check.py`
assert 316/243, 5344744/4782969 and the 46-node size, and make T7's antichain
check fail when the proxy is feasible (Finding 5). Disclose the change on the
card; it does not touch the statement.
