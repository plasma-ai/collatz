---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grade
title: 'Grade: L610 refutation review'
desc: |
  Grade of the L610 refutation-charge review of the statement frozen on
  2026-10-07, by a fresh-context grader distinct from author and reviewer
  (Claude Opus 5.5): assignment, contract and independence checks, the
  verbatim filing confirmed, exposures ruled immaterial, reruns of the
  author evidence and the reviewer's leg, an own numeric and hop leg,
  re-derivations, the tier-0 L591 edge ruled an explicit antecedent; grade
  PASS, tier 1 asserted with conditions.
tags: []
sources: []
created: 2026-10-07T23:31:31Z
updated: 2026-10-07T23:31:31Z
---

# Grade: L610 refutation review

***

- **Grader:** a separately spawned fresh-context grader, model Claude Opus
  5.5. It is distinct from the author and from the reviewer. It was given
  only this grading assignment.
- **Report graded:** `report.md` in this folder
  (`wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/`),
  with the reviewer's leg `independent_leg.py` and its output
  `independent_leg_output.txt` beside it. The reviewer was a fresh-context
  reviewer, model Claude Opus 5.5. Its verdict is **refutation-failed**,
  read as an explicit conditional on L591 (A.4) and (C.2).
- **Filing facts:** the reviewer's tool harness did not let it write its
  report, so it returned the report's full text. The commissioner filed
  that text verbatim as `report.md` on 2026-10-07T23:24Z, before this
  grade. On 2026-10-07 the grader compared the filed file with the
  returned text, which the commissioner kept outside the repository. They
  are byte-identical (27,160 bytes each, final newline included).
- **Subject:** L610 as frozen on 2026-10-07. This is the `statement:`
  field of `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md` (the
  card has no Conventions or Scope paragraphs), and the evidence programs
  `evidence/main.py`, `evidence/resolve_recheck.py` and
  `evidence/two_run_sweep.py` under that folder (the evidence `_index.md`
  and `evidence/verify/` excluded). It also includes the statement fields
  and `wiki/standing.md` rows of L29, L328, L379 and L591. There are no
  library sources. The assignment also named
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_proof.md`, which does not
  exist (section 1). The reviewer read the commissioner's extraction, an
  ignored temporary file that is not retained.
- **Grade: PASS.** **Tier asserted: 1**, for the statement as frozen on
  2026-10-07, read as the statement itself frames it: the displays it
  asserts outright, and the rest as implications from L591's clauses
  (section 7). The conditions are in section 9.

## 1. The assignment

I checked the reviewer's assignment against the seven items and the
exclusions of `docs/verification.md` "Independence and the assignment".

- Item 1 (a refutation charge) is present.
- Item 2 names the whole statement field with its in-statement convention.
  It lists the consumed rows L29, L328, L379 and L591. My own reading of
  the frozen bytes agrees:
  - L379: the anchor convention and THEOREM U, giving (0.1).
  - L591: (A.4) in (2.2) and section 5; (C.2) and (C.3) in (1.1) and
    section 5.
  - L328: the equal face (2.3) only.
  - L29(i): the C-to-T lemma (c) and section 4.
  - L579, L580, L595 and L597 appear only in positioning sentences. No
    display or proof step consumes them.

  No consumed row is missing. The card's `depends_on` is the same four
  rows.

- Item 3 names the subject paths, the freeze date, the extraction's path
  and the standard cut. The card's Standing, Status, History, Roadmap,
  tier, evidence index and earlier records are excluded.
- **A defect of form in item 3.** It names `_proof.md`, which does not
  exist. The extraction's proof section is empty. Every proof of L610 sits
  inside its statement field, which the extraction carries whole. The
  reviewer disclosed this in its Subject block. Nothing the contract
  requires was withheld, so the defect is immaterial.
- Items 4, 5 and 6 are present: the whole of `docs/verification.md`, the
  "Tiers" section of `docs/anatomy.md`, the durable home, and dependency
  standing at verdict filing.
- Item 7 says this is a single claim and a fresh blind cycle on a repaired
  statement. Under "Grading and claim standing", a repaired statement is a
  new frozen subject that takes a tier only from a fresh blind review. The
  card records statement edits on 2026-10-07 (the closing clauses of
  sections 3(b) and 3(c)). This is a first cycle on a new subject. No
  prior-cycle attacks were owed, and none were supplied.
- **Exclusions.** The assignment carries no author plans, advocacy, sibling
  verdicts or earlier reports. The extraction's heading word
  "re-verification" and the phrase "repaired statement" say that earlier
  work happened, not what it found. They carry no mathematical content.

## 2. Subject fidelity

- The extraction's statement section equals the live `statement:` field of
  the card exactly (`diff` empty, 289 lines).
- The extraction's four premise statement texts equal the live
  `statement:` fields of the L29, L328, L379 and L591 cards. Its four
  premise rows equal the live rows in `wiki/standing.md`.
- Modification times, in UTC on 2026-10-07: the card, the three evidence
  programs, `wiki/standing.md` and the L591 card at 22:58:16Z; the
  extraction at 22:58:34Z; the reviewer's leg at 23:14:40Z, its output at
  23:18:30Z, and the filed report at 23:24:18Z. No subject file changed
  after the extraction was written.
- The extraction names the evidence programs but does not copy them, so
  the reviewer read them from the tree. They did not change during the
  review (above). The reviewer therefore read the frozen text.

## 3. The verbatim filing

**Ruling: a report written during the blind cycle and filed verbatim by
the commissioner meets the contract.**

- The contract governs the report's content and the durability of the
  record. It does not govern who performs the file write.
- The text is the reviewer's own, returned at the end of the blind cycle
  with its verdict. The commissioner added, removed and changed nothing.
  `cmp` of the two files is clean.
- Filing happens after the verdict and carries no mathematical content, so
  it is not communication into a blind review.
- The reviewer wrote its leg and output into this folder before the
  filing, as the report says. The leg reproduces its filed output exactly
  (section 6).
- The returned copy is kept outside the repository, so it is not a
  citation of this record. The filed `report.md` is the record.

## 4. Contract check

| Part | Present | Note |
| --- | --- | --- |
| Subject block | yes | Role, fresh context and model; subject paths and freeze date; the missing `_proof.md` disclosed; scope and convention; leg location, rerun line, expected time and exit rule; author reruns with their counts. |
| Independence section | yes | Separation, material read and not read, subject unchanged, the in-subject docstring exposure disclosed for ruling, no other exposure. |
| (a) Restatement | yes | Five parts. It keeps every quantifier and range ("every `M <= 10^100`", "every `d <= 10^100`", "at the tested conductors"), the bounded-bank and `m != m'` hypotheses, and the outright versus conditional split. |
| (b) Checklist verdicts | yes | All seven canonical modes, all twelve named patterns, the Collatz-specific 2-adic item and both neighbouring disciplines, each with an explicit verdict or "not applicable". "Verifier quotations" is correctly left to the grader (section 6). |
| (c) Weakest steps | yes | Three: the linear ceiling (3.2) with its point and slope steps; the closed form (3.1) with its four envelope steps and the fixpoint lemma; the floor (5.2)-(5.3) with the eps endpoint argument. |
| (d) Strongest attack | yes | The envelope crossover in the claim's own unit at 201 conductors, against the 0.02% margin the author table suggests; then the conditional framing; then a 98,304-hop simulation with two mutations. |
| (e) Dependencies | yes | Consumed rows derived from the frozen bytes; the live reading table as of 2026-10-07; L591's tier 0 flagged, with the conditional reading put to the grader. |
| Findings | yes | F1 to F5, each with its location and why it does not refute. |
| Verdict in full | yes | refutation-failed. |
| Retained code | yes | `independent_leg.py`: outward-rounded intervals, exact decisions, a log routine that raises when its enclosure does not close, and eight mutation controls. |

No part is missing.

**Path note.** The report names the extraction at
`tmp/review_L610/subject.md`. That path is ignored and does not resolve in
a clone. Section 2 shows that the extraction's statement and premise texts
equal the named repository files as they stood on 2026-10-07. The record's
index page must say so (condition 2).

## 5. Independence

- **Separation.** The reviewer received only the assignment and its read
  set. It reports no plans, advocacy, sibling verdicts or earlier reviews.
  It did not open the card, the evidence index or the earlier keeper
  harness.
- **Exposure 1: the `resolve_recheck.py` docstring.** The commissioned
  evidence says its certificates N1 (the 3(b) slope step) and N2 (the eps
  branch monotonicity) "close the gaps the earlier checks found". It also
  cites a `RESOLUTION.md` that is not in the tree. `main.py` similarly
  speaks of "the plan" and "the plan's 7.5e13 line". These texts lie inside
  the subject, since the cut carries the evidence programs. They show where
  earlier checks found gaps but not what the gaps were.
- **Exposure 2: names and rows.** One directory listing showed the file
  names `verify/_index.md` and `verify/main.py`, unopened. Reading
  `wiki/standing.md` also showed its header and the unrelated rows L1 and
  L2.
- **Content test.**
  - Nothing in the report could only have come from these texts. The slope
    step and the eps endpoint argument are both stated in the frozen
    statement itself, in sections 3(b) and 5. The 7.5e13 line is named
    there too.
  - The report re-derives both steps in its own terms. Its threshold for
    the decreasing piece (19.54) is sharper than the statement's "c >= 20",
    which shows independent work.
  - The strongest attack, computing the crossover on 201 conductors, is not
    suggested by the docstring. Neither are F1 to F4, which include defects
    in `resolve_recheck.py` itself.
  - The charge did not weaken. The report pushed five findings and put the
    L591 question to the grader rather than settling it in the author's
    favour.

  **Ruling: both exposures are immaterial.** The record's index page and
  the card's Standing must state them and this ruling (conditions 2
  and 4).

- **Grader's own independence.** I am a separate fresh-context session. I
  read the card's Standing, the earlier keeper index and the L611 report
  only as grader, after confirming the frozen subject. I used none of them
  as a source for any check. The reviewer and I share a model. The
  contract requires distinct sessions, not distinct models.

## 6. Grader's checks and re-derivations

**Reruns** (from the repository root on 2026-10-07, with output sent to
ignored scratch so that the tree stayed unchanged):

- `python3 main.py --output <scratch>/main_results.json` from the evidence
  folder: 15 `PASS` lines, `RESULT PASS`, exit 0. The least certified
  gamma on the 5e11 grid prints as `94000000000000`, and the realized-hop
  control's largest `d` is 6 against a ceiling of 2.87e14.
- `python3 resolve_recheck.py <scratch>/resolve.json`: `36/36 certificates
  hold`, `RESULT PASS`, exit 0.
- `python3 two_run_sweep.py --output <scratch>/sweep.json`: 8 `PASS`
  lines, 100,554 seeds, 1,888,645 hops, 695,100 hops with `m' <= 31`, both
  mutation counts 695,100 and 334,644, exit 0.
- `python3 .../refutation_review/independent_leg.py`: `48/48 checks behave
  as stated`, `RESULT PASS`, exit 0, in 3 min 47 s. Its output equals
  `independent_leg_output.txt` exactly. The eight mutation controls (A10,
  A11, C4, D4, D5, E3, E10, E12) come out false as required. Its docstring
  says "about two minutes" and the report "about four"; the second is
  right.

These match every count the report states.

**Grader's own program**, `grader_checks.py`, filed beside this grade with
its output `grader_checks.out`. It uses the standard library only and has
two parts, each by a route the reviewer did not use:

- Part N recomputes the tight numeric sentences in 60-digit `decimal`
  arithmetic, as a cross-check, not a certificate. Results:
  `exp(10 - delta) = 21301.077`; `100 A_2 = 22844.615`;
  `K/(A_2 log 2) = 1.65e10`; `eps(1) = 2.17e-9` and
  `eps(1e100) = 1.3814e-8`; the tail at `10^100` is `3.8e-13`;
  `1.0000001 K = 2.61687e12 <= 2.4e12 log 3 = 2.63667e12`; the 3(b) point
  bound `1.028605e14 < 9.4e13 log 3 = 1.032696e14`; the slope bound
  `0.02784 < log 3`; the point step at 9.35e13 fails (mutation control);
  at nine conductors from `M = 1` to `10^100`, `Psi_0(M)` exceeds the
  envelope crossover and `c_M >= e^11`; the largest crossover ratio is
  `9.3618e13`, at `M = 10^100`; and the envelope permits a `t` above the
  7.5e13 line at `M = 3` (crossover 8.85e13 against 8.24e13).
- Part H walks the T-orbits of every start from 1 to 60,000 forward and
  cuts them into L379 hops: 955,736 hops, 25,952 of them with `m = m'`. On
  every hop it checks in exact arithmetic (0.1), the landing value, the bit
  identity and the exact binary word of (0.3), the run bound,
  `h | 2^g - 1`, (0.2) with `f < 2`, a stricter integer form of (1.2),
  (C.3) on the power-of-3 face, and on the face `m = m'` a stricter form of
  the L328 bound. There are no failures. The carry-sign mutation of (0.1)
  holds on no hop (mutation control).
- Result: `23/23 checks behave as stated`, exit 0, about one minute.

**Re-derivations.** I re-derived each load-bearing step from the frozen
statement and premise texts.

- **(0.1)-(0.3).** From `x = 2^d m - 1`, `d` odd steps of T give
  `3^d m - 1`, and `g` halvings give `x'`. So
  `m' 2^{d'+g} = 3^d m + 2^g - 1`. Then
  `3^d m = (m'-1) 2^{d'+g} + (2^{d'} - 1) 2^g + 1`, three blocks in
  disjoint bit ranges, since `m' - 1` is even. `log f` lies in
  `(0, 2^g/(3^d m))` because `log(1+u) < u`, and `2^g <= 3^d m - 1` gives
  `f < 2`. The run count is at most the bit length of `m' - 1` plus three.
- **(1.1)-(1.2).** For `m` not a power of 3, (C.2) with
  `log 2 <= log H_m <= lambda_M` gives the first branch. For `m = 3^r`
  (including `m = 1`), (C.3) gives `g <= 2 + log_2(d + r)` with
  `r <= lambda_M/log 3`. The bound (1.2) follows from `2^g < 3^d m` and
  `m' 2^A < 2 * 3^d m`. It uses nothing from L591.
- **The section 2 Lemma.** With `h = gcd(m, m')`, `h` divides `2^g - 1`.
  When `a != b`, `-log f = d log 3 - A log 2 - log(b/a)` is (A.4)'s form
  with `r = d >= 1`, `s = A >= 2`, `H(a, b) <= lambda_M` (since
  `max(a, b) >= 3`) and `log(e max(r, s)) <= log(e B_M(d))`. This gives
  (2.2). When `a = b`,
  `log f = log 2 * d * |A/d - log_2 3| > log 2 / (360 d^{13.3})` by L328
  with `q = d`. This gives (2.3). Substituting (1.1) gives
  `d log 3 < R_M(d)`.
- **(3.1).** I checked the four envelope steps at their corners, as the
  report does. At `(t, lambda) = (1, log 2)`:
  `2t + 2 + lambda/log 2 = 5 < 8 t lambda = 5.545`;
  `t/log 2 + 1/log 3 = 2.353 < e t = 2.718`; and
  `1 + lambda/log 3 = 1.631 < 3 lambda = 2.079`. In each, the right side
  grows faster than the left. The L328 face is at most `20 S`, because
  `log(360/log 2) = 6.25` and `13.3 < 20`. Then `P(t) <= S`, the second branch of `G` times
  `log 2` is at most `log 12 + log t + log lambda <= S`, and
  `K lambda (1 + log(8 t lambda)) <= K lambda S`. Together they give
  `t log 3 < (A_2 lambda log 2 + 1 + K lambda) S^2 <= 2 lambda W S^2`. In
  the fixpoint lemma, `phi(u) = u/(A + log u)^2` increases where
  `A + log u > 2`. At `u_0 = 4 c v^2`, `phi(u_0) >= c` is
  `v >= log 4 + 2 log v`, which holds for `v >= 21`. So `t < u_0`.
- **(3.2).** Part N reproduces the point step at `gamma = 9.4e13` with a
  0.4% margin, the slope bound with a factor of 39, and the failure at
  9.35e13. The increasing pieces are bounded at `log 10^100` and the
  decreasing piece at `log 2`. The decreasing piece needs
  `c > 14.3(1 - log log 2) = 19.54`, and `c = 467.7`. By the Dini
  mean-value inequality, the pinch fails for every `t >= gamma lambda_M`.
- **Section 3(c).** `R_M` is nondecreasing, because `P`, the second branch
  of `G` and both terms of the last maximum are. So each refinement stage
  is a valid bound. The finite sub-claim at the tested conductors is
  certified exactly by the reviewer's C6, not by `main.py`'s float
  decision (F3).
- **Section 4 and the C-to-T lemma.** For odd `t_k`, `C(t_k) = 3 t_k + 1`
  is even, and `C` again gives `T(t_k)`. The blocks `[j(k), j(k+1))` tile
  the indices. Boundedness transfers both ways, and L29(i) gives pairwise
  distinct `c_j` tending to infinity. So the `t_k` and the anchors are
  pairwise distinct. A source anchor determines `(d, m)`, so (4.1) counts
  at most `ceil(M/2) Psi_0(M)` pairs, and (4.2) is `2^d m - 1 < 2^{Psi_0} M`.
- **Section 5.** When `y <= d`, (1.2) at level `m` gives
  `max(d, A) < (2 + 1/log 2) d + 2 < 6d`. Summing (C.2) and (C.3) gives
  `g log 2 <= A_2 log 2 y P(d)^2 + 3 log 2 + log d`, since
  `log_2(1 + 1/log 3) < 1`. The height is at most `y + lambda'`. These give
  `y C(d) > Z(d)`. When `y > d`, `Z <= d log 3 < y C(d)`. Then
  `log m >= y - log 2`. For (5.3), on `P`'s log branch `L(d) >= P(d)` and
  `dP/du >= 1/2`, so eps increases there. On the constant branch eps
  decreases. So the maximum is at an endpoint, and Part N gives both. The
  22845 cap holds with threshold 21301.077.

**Rulings on the findings.**

- **F1 is confirmed, as wording.** The bold Lemma of section 2 and the
  22845 cap are not named in section 6's conditional list. However, the
  list of displays "asserted outright" is closed: (0.1)-(0.3), (2.3) and
  the C-to-T lemma. Neither the Lemma nor the cap is on it. The Lemma's
  proof cites (A.4) and substitutes (1.1), and the cap's own sentence
  attributes it to "(C.2) as filed". So no conditional conclusion is
  presented as unconditional. One more point in the same direction: (1.2)
  is on neither list but uses nothing from L591, so it is understated, not
  overstated.
- **F2 is confirmed.** `main.py` lines 233-236 use the upper bracket
  `c_hi_at_1` for lower-bound side conditions. `resolve_recheck.py` line
  254 uses `c1_hi` the same way. Line 264 uses `1/LN3HI` where a lower
  bound needs `1/LN3LO`. Every inequality is true by a wide margin, and the
  reviewer's B1-B12 and C5 certify each one on the correct side. The card's
  "How to verify" section already discloses the first two.
- **F3 is confirmed.** `realized_hop_control` cannot fail (largest `d` 6
  against 2.87e14). `mutation_K_over_1000_ceiling_refuted` (reported as
  `mutation_shrunk_K_detected`) does not change `K`. The two refinement
  checks decide on floats, contrary to the docstring.
- **F4 is confirmed.** `main.py` line 119 brackets `sqrt 3` above by
  `266/153`, about 0.38% high. This explains its crossover 2.16395e16 at
  `M = 10^100` against the tight 2.15563e16. `main.py` and
  `two_run_sweep.py` share the default output path `output/results.json`.
- **F5 is accepted.** The sentences about L580's visit-once step, the
  positioning against L579, L580, L595 and L597, "the post-tape obstruction
  class is cleared by construction" and "the near-critical staircase
  harness is passed" lie outside the read set. This acceptance does not
  cover them as claims about those rows. None is a premise of any display.

**Verifier quotations (grader's check).** The statement field quotes no
verifier. The card's Standing quotes rulings of the pre-repair batch pass
("the pinned card overstates what its author scripts certify", and others).
No filed report of that pass is in the tree: the phrases occur only on the
card, `evidence/verify/_index.md` paraphrases them, and the L611 report keeps
only the post-repair pass's verdict words for this row. So those quotations
cannot be checked against a filed record. This does not bear on the
statement, but the Standing must not present them as retained record
(condition 4).

## 7. Dependencies at verdict filing

| Row | Live `wiki/standing.md` on 2026-10-07 | Use in L610 | (e) reading |
| --- | --- | --- | --- |
| L29 | proved, tier 1, no stale mark | (i) in the C-to-T lemma (c) and section 4 | premise, satisfied |
| L328 | proved, tier 1, no stale mark | the face `m = m'`, (2.3) | premise, satisfied |
| L379 | proved, tier 1, no stale mark | anchor convention and THEOREM U, (0.1) | premise, satisfied |
| L591 | proved, tier 0, no stale mark | (A.4), (C.2), (C.3) in sections 1, 2, 3, 4 and 5 | explicit antecedent, see below |

No dependency grade is pending.

**Ruling on L591.** Part (e) says that a tier-0 load-bearing citation fails
the audit. The same section says that an explicit hypothesis of a
conditional statement is assumed, not certified, and that the audit can
warrant the implication while leaving its antecedent unresolved. The
question is which of the two L610 does with L591.

- Section 6 of the frozen statement says that (1.1), (2.2), (3.1)-(3.2)
  with 3(c), (4.1)-(4.2) and (5.2)-(5.3) "are stated as explicit
  conditionals on repaired L591(A.4) ..., (C.2) ..., and (C.3) ..., exactly
  as filed on that row — conditional on those clauses and nothing stronger,
  never a silent citation". It also names the displays asserted outright,
  and that list is closed.
- That is a statement-level hypothesis, not a labelled consumption. It
  differs from the case ruled in the L376 grade
  (`wiki/theory/g1_tower/L376_no_u1_return_pw/evidence/verify/refutation_review/grade.md`),
  where a clause only said it was "consuming" a tier-0 row and the tier
  was withheld. It matches the route the L115 grade describes
  (`wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_2/grade.md`,
  condition 2): a card made explicitly conditional can satisfy (e) for the
  implications while the antecedents stay tier 0.
- F1 does not change this, for the reasons given in section 6.
- (C.3) is the classical lifting-the-exponent law,
  `v_2(3^n - 1) = 1` for odd `n` and `2 + v_2(n)` for even `n`. The reviewer
  proved it, its leg checks it for all `n < 4000`, and Part H checks it on
  every power-of-3 hop. It stays an antecedent in the text, but it is not an
  open one.

**Reading applied.** (e) is met for L29, L328 and L379 as premises, and for
L591 as an explicit antecedent. The tier warrants the implication from
L591 (A.4) and (C.2), as L591's statement field reads on 2026-10-07. That
text equals the extraction's copy. The tier does not certify those
clauses.

## 8. Grade

**PASS.** The report meets the complete contract. Its independence record
holds, and the disclosed exposures are ruled immaterial. Filing the text
verbatim preserves the reviewer's report exactly. The `_proof.md` defect in
the assignment is immaterial.

The verdict refutation-failed is warranted:

- I re-derived every load-bearing step of sections 0 to 5.
- The three author programs and the reviewer's leg rerun as reported.
- My own numeric cross-check and orbit-walk hop leg found no defect.

**Tier asserted: 1**, for the statement field of L610 as frozen on
2026-10-07, under the conditions below. This acceptance covers:

- outright: (0.1)-(0.3), (1.2), (2.3) and the C-to-T lemma (a)-(c);
- as implications from L591 (A.4) and (C.2), with (C.3) classical: (1.1),
  the section 2 Lemma and (2.2), (3.1), (3.2), section 3(c), (4.1)-(4.2),
  (5.2)-(5.3), and the 22845 cap;
- the finite sub-claim of 3(c) at the tested conductors, as certified by
  the reviewer's C6.

It does not cover the positioning sentences of F5 as claims about other
rows. This grade is the acceptance. The card cites it and asserts no tier
of its own.

## 9. Conditions

1. **Conditional standing.** The card's Standing says that the tier
   warrants the displays listed above as implications from L591 (A.4) and
   (C.2), as they read on 2026-10-07, with L591 at tier 0. It says that the
   tier does not certify those clauses, and it lists which displays are
   outright. If L591's statement field later changes in (A.4), (C.2) or
   (C.3), the card discloses it. The acceptance then covers the implication
   from the 2026-10-07 text only, until a grader rules on the new text.
2. **Record page.** The record's index page names the reviewer and the
   grader by role and model only. It states that the report was returned
   by the reviewer and filed verbatim by the commissioner on
   2026-10-07T23:24Z. It states that `tmp/review_L610/subject.md`, named in
   the report, was an ignored temporary extraction that is not retained.
   Its statement and premise texts equal the named files as they stood on
   2026-10-07. It states that the assignment named a `_proof.md` that does
   not exist, and that every proof sits in the statement field. It also
   states the exposures and the ruling in section 5.
3. **Retained legs.** `independent_leg.py` with
   `independent_leg_output.txt`, and `grader_checks.py` with
   `grader_checks.out`, stay in this folder. The exact certification of
   the 3(c) sub-claim and of the fixpoint side conditions on the correct
   side rests on the reviewer's leg, not on the author programs (F2, F3).
4. **Standing text.** In the same change that records the tier:
   - Cite this grade and the report by path. Record the reviewer and the
     grader by role and model.
   - Close the Roadmap item and the "Next" item for post-repair
     re-verification.
   - Characterize this review only as `report.md` states it: verdict
     refutation-failed, the conditional reading, and findings F1-F5.
   - Do not present the quoted rulings of the pre-repair batch pass as
     retained record. No filed report of that pass is in the tree.
     Either cite a retained record or restate them as unretained history,
     without quotation marks.
   - State the exposures and the ruling in section 5.
5. **Non-binding repair items, none affecting the tier:**
   - (F1) name the section 2 Lemma, the 22845 cap and (1.2) in section 6's
     lists, and rename the smoothness bound `P` in the Lemma's proof. This
     edits the `statement:` field and therefore creates a new frozen
     subject with no tier until a fresh blind review.
   - (F2) decide the side conditions in `main.py` and `resolve_recheck.py`
     on the lower bracket.
   - (F3) replace `realized_hop_control` and
     `mutation_K_over_1000_ceiling_refuted` with checks that can fail, and
     decide the refinement checks exactly.
   - (F4) tighten the `sqrt 3` bracket. Give `main.py`,
     `two_run_sweep.py` and `resolve_recheck.py` default output paths
     that do not collide and that lie outside tracked folders. Remove the
     citation of the absent `RESOLUTION.md` or file its argument
     (convention 8).
   - Correct the leg's docstring run time to about four minutes. This is a
     mechanical edit, listed on the record's index page with its date.

   The evidence edits are disclosed on the card when made.
