---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grade
title: Grade of the second L325 refutation-charge whole-claim review
desc: |
  Grade of the L325 refutation-charge review of the repaired statement as of
  2026-10-07 by a separately spawned fresh-context grader (Opus 5.5):
  verbatim filing confirmed, contract and independence checked, the three
  disclosed exposures ruled immaterial, (a), (b), (c) and (e) re-derived by
  hand, author evidence and reviewer legs rerun, own spot-check added; grade
  PASS, verdict refutation-failed confirmed, tier 1 asserted with filing
  conditions, tier 2 declined.
tags: []
sources: []
created: 2026-10-07T21:44:01Z
updated: 2026-10-07T21:44:01Z
---

# Grade of the second L325 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, model Opus 5.5. Distinct
from the author and from the reviewer; given only this grading assignment.

- Report graded: `report.md`, filed beside this grade in
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/`.
  Filing facts: the reviewer's harness did not let it write report files, so
  it returned the report's full text, and the commissioner filed that text as
  `report.md` on 2026-10-07T21:38Z, before this grade. I compared the filed
  file with the commissioner's kept copy of the returned text (outside the
  repository); the two are byte-identical (21,423 bytes, `diff` and `cmp`
  silent). The reviewer's `review_checks.py` and `review_checks_output.txt`
  were already in the folder before the report's creation time
  (2026-10-07T21:27:04Z).
- Subject: L325 as frozen on 2026-10-07. The `statement:` field of
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  with its Conventions and Scope paragraphs, `_proof.md` beside it, and
  `evidence/main.py` (the evidence index and `evidence/verify/` excluded).
  Premises consumed: none. Library sources: none. Both `_index.md` and
  `_proof.md` changed that day; their last change is the statement repair of
  2026-10-07T21:10:00Z (their `updated` fields). The text the reviewer read,
  in the commissioner's extraction `tmp/review_L325/subject.md` (ignored
  scratch), is that text: at this grade (2026-10-07T21:44Z) the statement
  field, the Scope and Conventions paragraphs and the body of `_proof.md` in
  the tree are identical to the extraction.
- Review kind: tier-1 refutation-charge whole-claim review, a fresh blind
  cycle on a repaired statement (not a Lean fidelity audit). Reviewer's
  verdict: **refutation-failed**.

## Grade: PASS

## Tier asserted: 1

Under `docs/verification.md` "Independence and the assignment", a PASS grade
on a refutation-charge whole-claim review whose verdict is refutation-failed
is the tier-1 acceptance. This PASS accepts L325 at tier 1 for the statement
as frozen on 2026-10-07, read with the base time s_0 of (e) fixed (Finding 1
below). The card records the tier citing this grade and asserts none of its
own.

Tier 2 is declined. This review is not a whole-statement fidelity audit of
the Lean declaration `Collatz.L325.claim`, and no non-author clean-checkout
Lean gate was run.

## (1) The assignment against the exclusions

The assignment carries all seven items: the refutation charge; the whole
statement field with its convention and the consumed-premise list (none); the
exact subject by paths and freeze date, with the extraction path; the whole of
`docs/verification.md` and `docs/anatomy.md` "Tiers"; the durable home; the
dependency-standing instruction; and the cycle type (a single claim, a fresh
blind cycle on a repaired statement, so no prior-cycle attacks are supplied
and no disjointness from them is required). It contains no author plans,
motivation, advocacy or sibling verdicts.

I derived the consumed rows from the frozen bytes myself. The proof re-derives
(I1)/(I2) and says L92 is frame agreement only. L326 appears only in the
Remarks on the unproved converse. L63 is context for the omitted old clause
(d). L683 appears only in the Scope paragraph's composition sentence, outside
the statement, and (e) takes the floor as an explicit hypothesis. The list is
empty, as the commissioner stated.

One cut defect: the extraction carries two pieces of text the cut means to
keep from a blind reviewer. The Scope paragraph contains the card's own tier
remark on L325(e) ("tier 1 on the record below; it read tier 0 as of
2026-09-18T09:03:29Z"). The earlier commission redacted this kind of remark.
And `_proof.md` carries a "Gloss at filing", marked as not part of the
reviewed text, that recounts Finding 1 of the earlier review and its grader's
confirmation. Both are inside paths the cut makes travel, but they are
standing and earlier-review content. The reviewer disclosed both, so I rule
on them under (3).

## (2) Contract check

Every required part is present and identifiable:

- Subject block: reviewer role, fresh context, model; the frozen subject by
  repository-relative paths and the freeze date; the claim scope and
  convention, including that there is no clause (d) and that (e)'s floor is
  an assumed hypothesis; code location, rerun line, runtime and requirements.
  It names the date without the UTC time, although the named files changed
  that day; this grade supplies the time (above), and condition 1 carries it
  to the record. I do not void on this, because the extraction, the report's
  creation time and the identity check above fix the text exactly.
- Independence section: separation from authorship, material read (and what
  was not read: the card file, the evidence index, `evidence/verify/` outside
  its own folder, the L325 standing row), subject unchanged, and three
  exposures disclosed for a ruling.
- (a) Restatement: in the reviewer's own words, with every quantifier, the
  distinct-odd-points hypothesis of (c), the strictness condition on the
  dyadic bracket, the per-orbit and global forms of (e), and the convention.
- (b) Checklist: an explicit verdict on all seven canonical failure modes, all
  twelve named patterns and the Collatz-specific 2-adic item, with
  inapplicable ones marked. No item is silent.
- (c) Weakest steps: three, re-derived (the dyadic bracket in the infinite
  case, the bound and finiteness in (e), the logarithm constants with (I1) and
  (I2)).
- (d) Strongest attack: the free-s_0 reading of (e), with a proof that every
  positive orbit has infinitely many even steps, and why it fails against the
  written statement; five further attacks with outcomes.
- (e) Dependencies: derived from the frozen bytes, empty; the four mentioned
  claims classified, with their rows read at filing.
- Findings (four, numbered), an observation, and a Verdict spelled in full.

On the filing: the contract governs the report's content and its
independence record, not who writes the bytes to disk. The report was written
by the reviewer during the blind cycle, returned whole after its verdict, and
filed without change; the commissioner's only act was to place it, after the
verdict, so nothing reached the reviewer and the record's content is the
reviewer's. A report filed verbatim this way meets the contract. The limit is
that the kept copy is the commissioner's; the report's internal facts (its
creation time, the code beside it, the outputs I reproduced exactly) agree
with it.

Contract met.

## (3) Independence check and exposure rulings

The read set the report discloses is the extraction, the two law pages, the
evidence program and the two `tools/` helpers it imports (code in the
subject), and the `wiki/standing.md` header and rows for L92, L63, L326 and
L683. The rows go beyond the subject's premise rows (none), but item 6 and
contract part (e) ask the reviewer to read dependency standing at filing,
and reading mentioned claims' rows to classify them is that check; the header
and those rows carry nothing about L325. The reviewer did not read the L325
row.

Rulings by the content test (could anything in the report only have come
from the exposure; did the direction of an attack or the strength of the
refutation charge follow it):

1. The proof's gloss (prior Finding 1, its grader's confirmation, the
   2026-10-07 repair). Immaterial. Its mathematics, strictness of the dyadic
   bracket only for convergent sums, is written into the repaired statement
   itself ("the left strict when sum_j 1/x_j < inf"), so any reviewer of that
   statement must check it, and the assignment already said the statement was
   repaired. The report's weakest step 1 re-derives it in both cases from the
   statement. The report's strongest attack and all four findings concern
   other surfaces. The reviewer independently reached the substance of the
   earlier review's Findings 3 and 4 (s_0 fixed; "exact" means explicit),
   which the gloss does not mention, and went further on s_0 (the
   infinitely-many-even-steps proof and leg F), so its attack direction did
   not follow the earlier review. The gloss's own characterization of the
   earlier review, which the reviewer rightly left to the grader, I checked
   against `../refutation_review/report.md` Finding 1 and
   `../refutation_review/grade.md`: it is accurate.
2. The Scope paragraph's tier remark on L325(e). Immaterial. It carries no
   mathematics and no attack. The strength of the charge did not follow it:
   the report mounts a quantifier attack that, under the other reading, would
   have defeated (e); it runs 17 independent exact checks with three negative
   controls; and it files four findings.
3. The file names under `evidence/verify/` seen in a directory listing.
   Immaterial. Names only; no file was opened, and nothing in the report
   depends on them beyond naming the earlier review's folder, which the gloss
   already named.

No message beyond the assignment reached the reviewer. These rulings must
appear on the record's index page and in the card's Standing paragraph
(condition 2).

Independence met.

## (4) Mathematical check

I re-derived each clause in my own words.

- **(a).** A positive orbit has infinitely many odd points, since a run of
  halvings ends. Between consecutive odd points the T-values are at most
  (3x+1)/2 of the preceding one, so an unbounded orbit has unbounded odd
  points. If the odd points did not tend to infinity, some value would recur
  infinitely often, the orbit would be eventually periodic by determinism,
  hence bounded. The converse is trivial. A repeated value forces eventual
  periodicity, so a non-eventually-periodic orbit has distinct values. Both
  readings of x_k (odd points, T-values) give true sentences.
- **(b).** 2^{v_{j-1}} x_j = 3x_{j-1} + 1 == 1 (mod 3), and 2 == -1, so
  x_j == (-1)^{v_{j-1}} (mod 3), never 0. The consequences follow; if x_0 is
  divisible by 3 it can never recur.
- **(c).** With t = 1/(3x) in (0, 1/3]: ln(1+t) <= t by concavity;
  f(t) = ln(1+t) - t + t^2/2 has f(0) = 0 and f' = t^2/(1+t) >= 0; and
  t - t^2/2 - (5/6)t = t(1-3t)/6 >= 0. Summing (5/6)t_j <= ln(1+t_j) <= t_j
  gives 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p for every p and every
  orbit; both sides increase, so (1) <=> (2). (I1) telescopes
  2^{v_j} x_{j+1} = 3x_j(1 + 1/(3x_j)); then y_p = x_0 P_p gives (2) <=> (3);
  y_{p+1} - y_p = y_p/(3x_p) = 1/(3R_p) gives (I2) and (3) <=> (4). Each odd
  point lies in one block, where 2^{-(j+1)} < 1/x <= 2^{-j}; distinctness
  makes V_j finite; regrouping nonnegative terms is valid in [0, inf], so
  the non-strict bracket holds for full series. When sum 1/x_j is finite,
  the positive differences sum to a positive finite number, so the left
  inequality is strict; when it is infinite both sides are infinite. That is
  exactly what the repaired statement says. The ratio sum 1/x_j / ln P_p is
  a weighted mean of 3t/ln(1+t), which increases in t, so it lies in
  (3, 1/ln(4/3)] with 1/ln(4/3) = 3.4761...; 18/5 is valid and not sharp,
  and "exact" reads as "explicit".
- **(e).** An even step halves; an odd step at x gives
  2T(x) = 3x(1 + 1/(3x)). Over T-times s_0, ..., k-1:
  x_k 2^N = x_{s_0} 3^{O_k} P_win (hand instance: seed 7, s_0 = 0, k = 3,
  values 7, 11, 17, 26: 26 * 8 = 7 * 27 * (22/21)(34/33)(52/51) = 208). The
  window's odd values are odd points of the orbit, each once, so P_win is a
  finite sub-product of P_inf, and strictly smaller when P_inf converges,
  since infinitely many factors above 1 lie outside the window. On a
  divergent orbit whose own reciprocal sum is finite,
  P_inf <= exp((1/3) sum 1/x_j) < inf; at a W-tame k,
  x_k <= x_{s_0} 2^W P_win < x_{s_0} 2^W P_inf; values at distinct times are
  distinct by (a); so for each fixed s_0 and each real W there are finitely
  many tame times. The argument uses the floor only on the orbit at hand, so
  the per-orbit implication holds, and the written "Contrapositive" sentence
  is true unconditionally; the dyadic divergence follows by (c). With s_0
  free, every even step would give a 0-tame time and the conclusion would
  say no divergent orbit exists, which is not proved. The statement's own
  bound x_{s_0} 2^W P_inf names a single s_0, so the fixed reading is the
  statement's meaning; I agree with the reviewer that this is a wording
  defect, not a refutation.

The proof is complete for (a), (b), (c) and (e). One sentence in the proof
is false as written: the (1) <=> (5) display keeps a strict "<" on the left
with "strict once the orbit is nonempty", which fails for a divergent full
series. The statement no longer asserts it, the proof's own argument
establishes what the statement asserts, and no step uses the strictness. It
is a proof-text overstatement (the reviewer's observation), not a gap;
condition 4 offers the repair.

Reruns (repository `.venv`, Python 3.14.6, from the worktree root):

- `evidence/main.py`: full exit 0, 8/8 checks, 0.77 s; `--quick` exit 0,
  8/8, 0.14 s. Matches the report.
- `review_checks.py`: full exit 0, 17/17, 8.1 s, its output identical to
  `review_checks_output.txt` (236,361 tame pairs); `--quick` exit 0, 17/17.
  I read the code: the T-clock valuation count, the alternating-series
  enclosures (lower bound at 40 terms, upper at 41, correct for a decreasing
  alternating series), the prefix comparisons in the conservative
  direction, and the all-pairs ledger are correct. Leg F is tautological by
  construction and the report labels it an illustration. Leg D's
  "off-by-one" control equals the lower bound, so it shows only that the
  lower sum is not an upper bound; harmless.
- My own spot-check, `grader_spotcheck.py` with its output
  `grader_spotcheck.log` in this folder, on seeds neither program used and
  with the standard library's 80-digit decimal logarithm as its primitive:
  the one-step mod-3 congruence for every odd x in (3*10^5, 4*10^5]; the
  congruence along eight large orbits; the constants 3 and 18/5 on every
  prefix; the per-term ratio maximum 1/ln(4/3) in (3.476, 3.477), with a
  negative control at 3.4 that fails at x = 1; (I1)/(I2) exact; the dyadic
  bracket on every prefix; the ledger and the tame bound (both the window
  bound and the strict whole-prefix bound) on all pairs of four fresh
  T-trajectories at W = -1, 5/2 and 4 (185,247 tame pairs); and the hand
  instance. Exit 0, all legs pass. Its first run flagged its own
  distinctness check because the orbits reached 1 and repeated it; I fixed
  my script to stop at 1, and nothing in the claim was involved.

Findings assessed:

- Finding 1 (implicit s_0): agreed; wording only under the statement's
  coherent reading. The tier covers that reading (condition 3).
- Finding 2 ("exact" constants): agreed; explicit, valid, not sharp.
- Finding 3 (strict "below"): agreed; true, and the proof omits the reason
  P_win < P_inf, which finiteness does not need.
- Finding 4 (overloaded x): agreed; every reading checked is true.

Dependency standing at verdict filing and at this grade: no row is consumed,
so (e) holds vacuously. The live rows read at this grade agree with the
report's reading: L92 proved, tier 0; L63 proved, tier 1; L326 proved,
tier 0; L683 proved, tier 0. None is a premise, so no later standing change
can make this acceptance stale. No pending grade bears on it.

## (5) Verdict on the grade

PASS. The report meets the contract; it was filed verbatim; its independence
record is accurate; the three disclosed exposures are immaterial under the
content test; and the verdict refutation-failed is warranted by my
re-derivations, the reruns and my own spot-check.

## (6) Conditions for filing

1. The card's Standing paragraph records the reviewer and this grader by
   role and model only, cites `report.md` and this `grade.md`, writes the
   verdict refutation-failed in full, and names the subject as the
   statement field with its Conventions and Scope paragraphs, `_proof.md` and
   `evidence/main.py` as they stood on 2026-10-07 after the repair of
   21:10:00Z (unchanged through the review and this grade). The card asserts
   no tier of its own; tier 1 cites this grade.
2. The record folder's index page and the card's Standing paragraph state the
   three exposures (the proof's gloss, the Scope paragraph's tier remark on
   L325(e), the directory listing of file names) and this grade's ruling that
   each is immaterial.
3. The Standing paragraph says that the tier covers (e) read with the base
   time s_0 fixed, for every s_0 and every W. Adding "fix a base time s_0"
   to the statement field would make a new frozen subject that this record
   does not cover, so do not edit the statement field under this
   acceptance.
4. Optional, outside the statement field: the `_proof.md` (1) <=> (5)
   display may be aligned with the statement by writing "<=" on its left and
   replacing "(the left inequality is strict once the orbit is nonempty since
   1/x_p > 2^{-(j+1)} strictly)" with "(the left inequality is strict when
   sum_p 1/x_p < infinity, since the positive differences
   1/x_p - 2^{-(j+1)} then sum to a positive finite number)". Made exactly so
   and disclosed on the card as where the current text differs from the
   reviewed text, it leaves this acceptance in force. Findings 2 to 4 need no
   change.
5. Future extractions under this claim should redact standing remarks about
   the claim itself and glosses recounting earlier reviews, and disclose the
   redaction, as the earlier commission did.
6. Keep `review_checks.py`, `review_checks_output.txt`,
   `grader_spotcheck.py` and `grader_spotcheck.log` in this folder with the
   report.
7. Tier 2 stays unwarranted until an independent whole-statement fidelity
   audit of `Collatz.L325.claim` is graded and the non-author clean-checkout
   Lean gate is run at that promotion.
