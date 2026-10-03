---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/grade
title: 'Grade of the L111 (super-logarithmic crash exclusion) refutation-charge review'
desc: |
  Grade of the L111 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session:
  contract and independence checks with the content test, the grader's own
  re-derivation of the fence constant and of the certified form, an
  independent recomputation of the reviewer's fence witness, reruns of the
  author evidence, the reviewer's legs and the five planted controls, and
  a ruling on the fence-sentence finding.
tags: []
sources: []
created: 2026-09-18T20:45:00Z
updated: 2026-09-18T20:45:00Z
---

# Grade of the L111 (super-logarithmic crash exclusion) refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Role:
grader under the Collatz corpus verification contract, distinct from the author
and from the reviewer; spawned separately with only this assignment.

- **Report graded:** `report.md` in this folder (reviewer: fresh-context
  session, Claude Fable 5.1; verdict **refutation-failed**; one medium
  finding against the (iv) fence sentence, five low findings), with the
  reviewer's `independent_checks.py` beside it and its five planted copies
  under `planted/`.
- **Subject:** L111 (super-logarithmic crash exclusion) frozen on
  2026-09-18T14:25:53Z, read from a read-only worktree that held the repository
  as it stood on that date with a clean status. Repository-relative paths:
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_index.md` (the
  `statement:` field and the body's Conventions paragraph),
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_proof.md`,
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/_index.md`,
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py`,
  the `statement:` field of
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`, the
  `statement:` field of
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
  (supplied to the reviewer as an undeclared proof-cited row), and the L63,
  L29 and L111 rows of `collatz/standing.md`. The frozen extraction the
  reviewer read (a scratch folder, not filed) is byte-identical to the
  worktree's `_proof.md`, `evidence/_index.md` and `evidence/main.py`
  (checked with `diff`), and its `statement.md` reproduces the `statement:`
  field verbatim.
- **Review kind:** refutation-charge whole-claim review of the statement, proof
  and evidence. L111 has no Lean declaration; no fidelity audit is involved and
  tier 2 is not in question.
- **Law read by the grader:** `wiki/verification.md` (Independence and the
  assignment; Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific) and `wiki/anatomy.md` (Claims; Tiers), both as of
  2026-09-18T14:25:53Z.
- **Grader's own code:** `grader_spotcheck.py` beside this grade
  (standard library only; `python3 grader_spotcheck.py`, exit 0 iff all checks
  pass, about 30 s). It evaluates the real display in 80-digit Decimal and
  compares it with the integer certified form, recomputes the fence witness
  with certified floors, and uses a different upper bound of e^3 from the
  reviewer's. Run at grading: `ALL CHECKS PASS`, exit 0.

## Grade

**PASS.** The report meets the complete contract, its independence record
holds under the content test, and its verdict **refutation-failed** is
warranted by what the grader checked: clauses (i), (ii), (iii) and the scope
extension in (iv) are proved by the supplied argument from L63's statement at
tier 1, the evidence reruns green and says what it does and does not check,
and the one real defect the review found -- the (iv) fence sentence is false
under its natural universal reading -- is a statement-precision defect in a
scope disclaimer that errs in the safe direction (the argument excludes more
than the fence admits), touches no mathematical assertion of (i)-(iv), and is
repaired by narrowing the sentence to what the review verified. It is not a
disproof of the claim's assertions and does not make the verdict
refuted-as-stated.

## Tier asserted

**Tier 1**, under the law's rule that a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the acceptance. The
tier-1 mark is recorded on the card only under Condition 1 below (repair of
the fence sentence at filing, disclosed in Standing); if the statement is left
as reviewed, the record is filed with the verdict but without the tier-1 mark
until the repair lands. Tier 2 is not asserted and not in question.

## (1) Contract check

Every required part is present and identifiable.

- **Subject block** (report lines 9-80): reviewer role and model; frozen
  revision in short and full form with the worktree check; the extraction
  folder and the repository-relative paths it was taken from, file by file;
  the law pages and `tools/` files read with reading depth; what was not
  read; code location and rerun instructions; exact claim scope and convention
  (map C, the L63 quantities, natural logarithms fixed by the 1/2 and by the
  commentary value 0.093, the four clauses and the fence).
- **(a) Restatement** (lines 82-100): all quantifiers, the divergence
  hypothesis, the word-intrinsic D_p(w), the four clauses and the fence, in the
  reviewer's own words.
- **Attacks** (lines 102-203): eleven, including both branches of (i), the
  log-base check, (ii) and its rational pivot, the (iii) profiles and their
  realizability, the (iv) extension, the fence sentence, the certified-form
  derivation, the evidence's coverage, a structurally different reproduction
  route through the exact identity n_p = n_0 M_p P_p, five planted controls,
  and a sanity check of the consumed L63(ii) constant.
- **(b) Checklist verdicts** (lines 205-264): each of the seven canonical
  failure modes and each of the twelve named patterns carries its own verdict,
  with inapplicable modes marked; the Collatz-specific 2-adic conjugacy mode
  and the two neighbouring disciplines are addressed. Verifier quotations are
  correctly left to the grader (the card's standing text is outside the
  reviewer's subject); see (5) below.
- **(c) Weakest steps** (lines 266-286): three, re-derived: the k_p = 0
  branch of (i), the passage from (i) to the exclusion in (ii), and the (iv)
  extension.
- **(d) Strongest attack** (lines 288-328): the fence sentence, with an
  explicit witness word, exact failing cuts, the analytic failing range, a
  contrast check, and the reason it does not refute the claim as a whole.
- **(e) Dependencies** (lines 330-357): L63 consumed clauses named, standing
  read from the frozen rows (proved, tier 1, no `standing: stale`), the
  reviewer's lack of live-ledger access disclosed; L29 resolved as terrain and
  not consumed.
- **Numbered findings** (lines 359-409): six, each with severity and
  load-bearing status.
- **Evidence rerun** (lines 411-448): verbatim rerun lines with exit codes and
  check counts; reviewer code and planted controls with their exits.
- **Verdict** (lines 450-458): refutation-failed, spelled in full, with the
  opposite verdict named in full.
- **Limitations** (lines 460-484): definitions taken from the convention
  sentence and L29, the L29 standing row not supplied, L63 taken at tier 1,
  the analytic-only range of the witness, the float scan disclosed, no
  live-ledger access, reading depth.
- **Independence** (lines 486-507): separation from authorship, allowed and
  actually read material, subject unchanged, no exposure, writes confined to
  scratch, date.

The reproduction leg is not required for a single claim, but the report
supplies one whose route differs structurally from the author's (identity
route, never touching k_p, e_p or n_0 in the comparison) and names why a
bookkeeping or sixth-power bug cannot affect both routes the same way.

## (2) Independence check

- **Read set.** The report says the reviewer read the extraction folder in
  full, `wiki/verification.md` in full, `wiki/anatomy.md` Tiers, and named
  files of `tools/` with line ranges, and opened no claim card, research page,
  `evidence/verify/` folder, review or grade, and ran no tree search. The
  extraction contains exactly what the contract allows: the `statement:` field
  with the body's Conventions paragraph, the proof, the evidence excluding
  `evidence/verify/` (L111 has none), the premise statement fields, and the
  standing rows. The `tools/` files are required inputs of the evidence.
- **Content test.** Nothing in the report could only have come from excluded
  material. The card's Standing paragraph as of 2026-09-18T14:25:53Z
  (excluded) describes an earlier unrecorded review whose attack routes were
  Beatty families with gamma < alpha, at-threshold "floor-rider absorption"
  and a 2-adic minimal-realizer lifting leg. The report's attacks -- the
  identity-route reproduction, the five planted controls, and a fence witness
  built as the floor of a real profile with a sqrt(log) offset -- follow none
  of those routes; the fence witness in fact goes past what the earlier
  review is said to have checked (bounded offsets) rather than repeating it.
  The refutation charge was pressed to a real finding against the statement,
  so the strength of the charge did not follow any encouragement.
- **Delegation and messages.** The report records no delegation, no messages
  sent or received, no excluded communication or search exposure; the
  reviewer's writes were confined to the scratch review folder, and the
  worktree at grading has a clean status at the frozen commit.
- **Assignment defect disclosed and resolved.** The extraction flagged L29 as
  an undeclared proof-cited row. The reviewer disclosed it and resolved it as
  terrain, not consumed; the grader concurs (see (4)). L29 stands at tier 1 in
  both the frozen and the live ledger, so the resolution does not bear on (e)
  either way.

The independence facts are recorded and consistent with the file system state
the grader observed. No exposure ruling is needed.

## (3) Mathematical check by the grader

The verdict was not taken on trust. The grader re-derived the load-bearing
steps, rechecked the certified form, recomputed the fence witness, and reran
every program.

**(i), k_p >= 1 branch.** L63(iv), on an orbit whose odd-step values among the
first p steps are pairwise distinct, gives D_p >= -(log n_0 + 1/2 + (1/6) log
k_p)/log 6 for k_p >= 1. Since the odd steps are among the first p steps,
k_p <= p; log is increasing, so log k_p <= log p, the subtracted term grows,
and the bound only drops: D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6. On a
divergent positive orbit distinctness holds at every p by L63(ii)'s own
parenthetical. Correct.

**(i), k_p = 0 branch.** At such a cut every step was a halving, so n_p =
n_0/2^p is a positive integer, 2^p <= n_0, and D_p = -alpha p = -p log 2/log 6
>= -(log n_0)/log 6 (this is L63(i) with the empty product). The displayed
bound is lower still because 1/2 + (1/6) log p >= 0 for p >= 1. Equality at
n_0 = 2^t, p = t, confirmed exactly in the grader's check 4. Correct.

**Certified form.** For k_p >= 1 the display is equivalent to 6^{D_p} n_0
e^{1/2} p^{1/6} >= 1, i.e. (3^{k_p}/2^{e_p}) n_0 e^{1/2} p^{1/6} >= 1; all
factors are positive, so raising to the sixth power gives the equivalent
3^{6 k_p} e^3 p n_0^6 >= 2^{6 e_p}. Replacing e^3 = 20.0855... by 20 < e^3
makes the integer comparison sufficient for the display, not equivalent to it;
the direction is the safe one. The k_p = 0 branch's `n_0 >= 2^e` (with e = p)
is exactly the outright floor. Grader's check 1: on 2012 random tuples near the
boundary where the certified form holds, the real display (80-digit Decimal)
holds; check 1': on 1988 tuples where the necessary form with an upper bound
of e^3 fails, the real display fails. Check 2: the k_p = 0 branch equivalence
on all n_0 < 300 and p < 40 plus three large n_0. All pass.

**(ii).** Dividing (i) by log p > 0 for p >= 2: D_p/log p >= -1/(6 log 6) -
(log n_0 + 1/2)/(log 6 log p); the second term tends to 0, so liminf D_p/log p
>= -1/(6 log 6). If a divergent positive orbit realizes w then D_p = D_p(w) for
every p (the itinerary is the parity word with 1 = odd, and k_p counts ones),
so liminf D_p(w)/log p >= -1/(6 log 6) directly, contradicting L < -1/(6 log
6). The proof's rational-pivot version reaches the same contradiction; its
">=" where ">" holds is weaker and still sufficient. Correct.

**(iii).** (-c p)/log p with c > 0, (-p/log p)/log p = -p/(log p)^2,
(-p^eps)/log p with eps > 0, and (-(log p)^2)/log p = -log p all tend to -inf,
so each profile has liminf -inf < -1/(6 log 6) and (ii) applies. "Every word"
is covered: the argument never uses golden-mean-ness, and a word containing
"11" is the itinerary of no C-orbit at all because 3n + 1 is even. Profiles
with c > alpha are no word's discrepancy (0 <= k_p <= ceil(p/2)), a vacuous
instance, not a false one. Correct.

**(iv) extension.** If n_i = n_j with i < j the orbit is periodic from index
i, since C is a function; so a non-eventually-periodic orbit repeats no value,
its odd-step values are pairwise distinct at every p, and L63(ii) and (iv)
apply verbatim. For positive integer C-orbits the two classes coincide (a
bounded orbit takes finitely many values and repeats one), so the extension
adds no orbits; it is true and names the hypothesis the proof consumes.
Correct. L29 is not consumed: the direction used is determinism, and
"divergent implies no repeated value" is carried by L63(ii)'s statement.

**Fence sentence (Finding 1).** The grader confirms the reviewer's witness by
an independent derivation. Let T = 1/(6 log 6), alpha = log 2/log 6, and
m(p) = alpha p - T log(p + 10) - sqrt(log(p + 10)) + 2, k_p = floor(m(p)).
The increment m(p + 1) - m(p) = alpha - b(p) with b(p) = T log((p + 11)/(p +
10)) + sqrt(log(p + 11)) - sqrt(log(p + 10)); both terms of b are positive and
decreasing in p (the second is an integral of the decreasing derivative
1/(2x sqrt(log x))), and b(0) = 0.0400 < alpha = 0.3869, so the increments of
m lie in (0.3469, 0.3869): k_{p+1} - k_p is 0 or 1, and since m(p + 2) - m(p)
< 2 alpha < 1 no two consecutive 1s occur; k_0 = floor(0.268) = 0. So w is a
golden-mean word. Its discrepancy satisfies D_p(w) = k_p - alpha p in
(-T log(p + 10) - sqrt(log(p + 10)) + 1, -T log(p + 10) - sqrt(log(p + 10)) +
2], so D_p(w)/log p -> -T: the liminf is exactly the threshold (the
convergence is slow, of order 1/sqrt(log p); at p = 10^8 the ratio is still
-0.256, but the analytic envelope closes on -T). Yet D_p(w) + T log p <= 2 -
sqrt(log(p + 10)) -> -inf, while (i) on any divergent orbit with start n_0
requires D_p + T log p >= -(log n_0 + 1/2)/log 6 at every p. So for every n_0
the floor (i) fails at every p with sqrt(log(p + 10)) > 2 + (log n_0 + 1/2)/
log 6, and w is the itinerary of no divergent positive orbit: it is excluded
by L111's own clause (i). Grader's checks 3a-3e: golden-mean to p = 50000
with certified 80-digit floors; ratio inside its envelope and below -T;
offset bound; at n_0 = 4, p = 1000 (k_p = 385, e_p = 615) the real display
fails with gap -0.1575 and the necessary integer form with UB = (27183/10000)^3
> e^3 fails too; the sufficient condition's onset for n_0 = 4 is p >= 11143 and
the display fails there and at four later cuts. All pass. Contrast (check
3f): the bounded-offset word k_p = floor(alpha p - T log(p + 10) + 1) satisfies
the real display with n_0 = 100 at every p <= 5000; and in general, if
D_p(w) >= -T log p - K for all p then (i) holds at every p for any n_0 with
(log n_0 + 1/2)/log 6 >= K, so such a word is indeed not excluded by this
argument.

Ruling on the reading: the sentence "a word with liminf exactly -1/(6 log 6)
is NOT excluded (the n_0-dependent constant absorbs any fixed offset)" is false
as a universal over words with liminf exactly the threshold, and the proof's
(iv) paragraph ("no word-intrinsic contradiction arises at liminf exactly
-1/(6 log 6) from this bound alone") carries the same over-broad universal.
Both conflate "liminf exactly the threshold" with "bounded offset below the
threshold line"; the parenthetical and the card's Fence paragraph show the
author had the bounded-offset case in mind. The sentence is a scope
disclaimer about the argument's reach, not an assertion about orbits; its
false reading cannot be consumed to derive a false mathematical statement
(it asserts no realizability), and it contradicts clause (i) of the same
statement, which forces the coherent reading to the narrower one under which
it is true. The reviewer's classification -- medium, not load-bearing, error
in the safe direction, filed for repair -- is right, and refutation-failed is
the warranted verdict. The defect is real enough that the ledger row, which
shows only the statement and the tier, must not carry a tier-1 mark next to
the unrepaired sentence: hence Condition 1.

**Reruns.** From the frozen worktree with `PYTHONPATH` set to it:
`evidence/main.py --quick` exit 0, `ALL CHECKS PASS (12 checks)`;
`evidence/main.py` exit 0, `ALL CHECKS PASS (18 checks)`; the check list and
order match the evidence page and the report. The reviewer's
`independent_checks.py`: exit 0, `ALL CHECKS PASS`, 63 s wall, printed values
matching the report (212070 cuts with k_p >= 1 and 2993 with k_p = 0 on
n_0 <= 3000; n_0 = 4 fails at p = 1000 with k_p = 385; n_0 = 20 at p = 10^7
with k_p = 3868524). Planted controls, each a one-line mutation of the author
harness shown by `diff`: `c1_lb21.py` (LB = 21) exit 1, certificate check
fails; `c2_repeat.py` (27 ridden to 115 steps) exit 1, distinctness fails;
`c3_no_n0.py` (n_0^6 dropped) exit 1, display fails on 27 and 703;
`c4_k0_branch.py` (k = 0 branch tightened) exit 1, fails on 64; `c5_no_p.py`
(p factor dropped) exit 0, all 12 checks pass -- confirming Finding 5 that the
data legs do not exercise the log p term. `Checker.finish` returns 1 on any
failure (`tools/core/harness.py` line 92), so the exits are the verdicts.

**Findings 2-6.** Finding 2 (extension vacuous as an enlargement) and Finding
4 ("every word" versus golden-mean) are correct observations and not defects.
Finding 3 (L29 cited, not consumed, `depends_on: [L63]` accurate) is correct;
see (4). Finding 5 is confirmed by control 5. Finding 6 is confirmed:
`tools/__init__.py` imports `tools.cli`, whose `main.py` and `utils.py` import
`typer`.

**A note on the reviewer's code.** Its docstring says floats never enter a
pass/fail test, but the golden-mean scan to p = 200000 and the p <= 20000
contrast check use float floors. The report's Limitations section discloses
the float scan and rests the all-p golden-mean property on the increment
argument, which the grader re-derived above; the grader's own check uses
certified Decimal floors. Not a defect in the review; the docstring line
should be softened at filing (Condition 5).

## (4) Dependencies

Read as of 2026-09-18T14:25:53Z in the frozen worktree and in the live checkout
of the repository as it stood on 2026-09-18T19:46:23Z: L63 proved, tier 1, no
`standing: stale` mark, `updated: 2026-09-18T13:45:00Z` in both; the L63 row of
`collatz/standing.md` is identical in both. L63 is the only load-bearing
premise, consumed through its statement's clauses (i), (ii) with the
distinctness parenthetical, and (iv); the proof uses nothing beyond what L63's
statement states. (e) passes under both the frozen and the live reading.

L29: proved, tier 1 in both ledgers. The proof's (iv) cites it as terrain
("consumed inside L63(ii)"); no step of L111 consumes L29's statement, since
the direction used is the contrapositive of determinism and L63(ii) itself
asserts that a divergent orbit repeats no value. `depends_on: [L63]` is
accurate, and the extraction's flag is resolved: no omitted consumed row.

## (5) Why PASS, and the standing text

The report meets the contract, its independence holds under the content test,
its attacks are serious (a real finding against the statement, five planted
controls with one telling survivor, a structurally different reproduction
route), and its verdict is warranted by the grader's own derivations and
reruns. The one real defect is a scope disclaimer's over-broad negative, in
the safe direction, whose correct form the review itself verified.

Verifier quotations on the card as of 2026-09-18T14:25:53Z (checked by the
grader, since the reviewer's subject excludes them): the Standing paragraph
describes an earlier fresh-context review of which "no record ... is retained
under `evidence/verify/`, so it confers no tier" -- an honest characterization
that warrants nothing and is contradicted by nothing here. It must not be
conflated with this record at filing (Condition 3).

## Conditions

1. **Repair the fence sentence and disclose it (decisive for the tier
   mark).** In the `statement:` field of `_index.md`, replace the sentence
   "a word with liminf exactly -1/(6 log 6) is NOT excluded (the n_0-dependent
   constant absorbs any fixed offset)" by its bounded-offset form, along the
   lines of: "a word whose discrepancy stays within a bounded offset of the
   threshold line, D_p(w) >= -(1/(6 log 6)) log p - K for some constant K (so
   liminf D_p(w)/log p = -1/(6 log 6)), is NOT excluded: for every n_0 with
   (log n_0 + 1/2)/log 6 >= K the floor (i) is satisfied by D_p(w) at every
   p >= 1 (the n_0-dependent constant absorbs any fixed offset)". This weakens
   the disclaimer to exactly what the report (attack 6, part (d), Finding 1)
   and this grade verified; it adds no assertion. In the same edit, repair the
   proof's (iv) paragraph from "no word-intrinsic contradiction arises at
   liminf exactly -1/(6 log 6) from this bound alone" to the same
   bounded-offset scope, with the reviewed mathematics of (i)-(iii) and the
   (iv) extension unchanged. The card's Standing paragraph states that the
   statement field and `_proof.md` differ from the reviewed text as of
   2026-09-18T14:25:53Z by exactly this precision repair, names the witness
   (the golden-mean word k_p = floor(alpha p - T log(p + 10) - sqrt(log(p +
   10)) + 2), liminf exactly the threshold, excluded by (i) for every n_0), and
   says the universal reading of the reviewed sentence is false. If the
   statement is left as reviewed instead, file the report and this grade with
   the verdict recorded but without the tier-1 mark, and say in Standing that
   the fence's universal reading is false with the retained witness and that
   the tier waits on the repair. The body's Fence paragraph and the `desc:`
   line ("no exclusion at equality") are outside the reviewed subject;
   reconcile them to the same scope in the same change.
2. **Retention at filing.** Retain under the card's `evidence/verify/` (one
   folder, named by the subject revision as the corpus's other records are):
   the report, this grade, the reviewer's `independent_checks.py` and the five
   planted copies under `planted/`, and the grader's `grader_spotcheck.py`,
   with rerun instructions rewritten to repository-relative paths (the report's
   rerun lines point at scratch folders and a worktree `PYTHONPATH`). A
   scratch-only copy does not satisfy the recomputation requirement. Records
   identify the subject by date (2026-09-18T14:25:53Z) and paths, with no names
   of people, seats, sessions or harnesses.
3. **Card reconciliation.** The card records tier 1 citing this grade, names
   reviewer and grader by role and model (fresh-context reviewer, Claude Fable
   5.1; separately spawned fresh-context grader, Claude Fable 5.1), asserts no
   tier of its own, checks the tier-1 roadmap item, and rewrites its Standing
   prose in the same change. The earlier unrecorded review described in the
   current Standing paragraph is not this record and confers nothing; keep the
   two distinct or drop the earlier description.
4. **Dependency standing at filing.** If the live ledger has moved past
   2026-09-18T19:46:23Z, re-read the L63 row of `collatz/standing.md`; the
   tier-1 acceptance stands only while L63 is proved at tier at least 1
   without a `standing: stale` mark. Nothing else is consumed.
5. **Recommended, not required.** State the determinism direction in the
   proof's (iv) in one clause instead of the L29 pointer (Finding 3); add
   "c > 0" to the "-c p" example (Finding 4); soften the reviewer code's
   docstring line about floats to match the report's Limitations; note on the
   evidence page that the data legs do not exercise the log p term and that
   the teeth probes do (Finding 5); mention the `tools` import chain's `typer`
   requirement or the `PYTHONPATH` need in the rerun note (Finding 6).
6. **Informational.** The literal `...` after the `main.py` link in
   `evidence/_index.md` is flagged for the integrator; it is not mathematical
   and does not bear on the grade.
