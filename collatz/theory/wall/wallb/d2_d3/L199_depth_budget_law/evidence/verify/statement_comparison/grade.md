---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/statement_comparison/grade
title: L199 statement comparison grade
desc: |
  Grade of the statement comparison by a grader distinct from the
  comparer and the author: an independent diff of the two statements and
  resolution of the differing phrase against the corpus of the frozen
  copy's time and today, every quotation, line number and date of the
  report checked, the attack on identity confirmed, two exposures
  recorded; grade PASS, verdict identical in meaning confirmed.
tags: []
sources: []
created: 2026-10-02T23:10:00Z
updated: 2026-10-02T23:11:24Z
---

# L199 statement comparison grade

Date: 2026-10-02 (UTC). Grader role: distinct from the claim's author and
from the reviewer whose report is graded. Read-only work on the repository
`the repository` (branch `main`, tree as of 2026-10-02);
nothing in the repository was changed.

Report graded:
`report.md` (beside this grade)
(dated 2026-10-02; verdict "identical in meaning").

Subject of the report: the `statement:` block of
`collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (current)
against the `statement:` block of the frozen reviewed copy
`collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_index.md.txt`.

## Grade

**pass.** The report extracted the right texts, found every difference,
resolved the one difference against repository sources that I re-read and
confirmed, attacked the identity rather than assumed it, and rests on
repository files only. Nothing load-bearing is missing.

**Grader's own verdict on identity: identical in meaning.** The two blocks
differ in one noun phrase. The frozen text names the failing hypothesis "the
L7 realization hypothesis"; the current text names it "the realization
hypothesis of L167's recession reduction (P7 of its proof)". At the time of
the frozen copy the corpus itself defined a bare "L7" on the wall pages as
P7 of L167's proof; P7's text is unchanged over the whole visible history;
and the predicate asserted of the hypothesis ("provably fails for the
class-family method at the horizon schedule") is word-identical. No
hypothesis, quantifier, constant, convention, scope clause or conclusion
changed.

## 1. Independent derivation (done before reading the report's reasoning)

**Extraction and diff.** I extracted both `statement:` blocks with a script
and diffed them at line and word level. Whitespace-normalized, the blocks
have 486 and 493 words and exactly one non-matching region: words 356-358 of
the frozen block, `the L7 realization hypothesis`, against words 356-365 of
the current block, `the realization hypothesis of L167's recession reduction
(P7 of its proof)`. Decomposed: `L7` deleted, eight words inserted after
`hypothesis`. Every line difference after that point is re-wrapping of
unchanged words. The 128 trailing words are identical.

**Provenance of the frozen text.** The frozen `_index.md.txt` and
`_proof.md.txt` are byte-identical (`cmp`) to
`math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` and `_proof.md` at
the repository's initial commit (2026-07-26T03:37Z). The frozen statement
block is also identical to the card's statement at the last revision before
the rewording (2026-09-17T16:57Z) and to the statement at the last revision
under the `math/` layout (2026-07-29). The rewording landed on
2026-09-17T18:18Z in the commit "State the mathematics in this repository's
words and adopt two harnesses", which also reworded the L199 proof's matching
sentence and the sibling card L200, and removed the g0_cycles index's
collision note.

**What "L7" denoted at the frozen copy's time.**

- No ledger row `| L7 |` exists at the initial commit, at the 2026-07-29
  state, at the 2026-09-05 move, or today; no `L7_*` claim directory exists
  anywhere in the history (`git log --all --name-only`).
- `math/g0_cycles/_index.md` at the initial commit (frontmatter `updated:
  2026-07-25T19:19:48Z`), lines 773-784, lists the prior registry's unfiled
  row L7 ("the a2-curve exclusion (row L7: every odd-step count k <= 10^5
  hosts no nontrivial positive cycle, conditional on the external floor
  H(V))") and states: "the wall pages that cite a bare "L7" mean the
  recession-reduction lemma P7 of L167's proof, a name collision repaired on
  those pages, not this row". The passage survived the 2026-09-05 move
  (lines 863-870 of the moved file) and was removed in the rewording commit.
- Whole-word census of `L7` at the initial commit (text files): the two
  g0_cycles index lines; the L199 and L200 ledger rows; L199 card line 46 and
  proof line 92; L200 card line 34 ("no L7-style class family (one residue
  class per scale, kill-direction responses forced by the class)") and proof
  line 72 ("an L7-style recession family must force ..."); a check-leg label
  in `math/models_computation/L496_first_dip_automata/evidence/verify/l436.py`
  line 32; a test fixture in `tools/tests/test_core/test_ledger.py` line 136.
  No wiki page mentions L7 at that state or at the 2026-07-29 state.
- The sentence's own content fixes the referent: it concerns the recession
  directions +e_{x+1}, +e_x of L167's kill and whether class families realize
  them at the horizon schedule. The registry row L7 is a cycle exclusion with
  no realization hypothesis. The frozen L199 proof (lines 84-95) ties the
  phrase to "a family of the kind L167's realization step consumes".
- The explicit form already existed on wall pages of the time: L204's proof
  line 8 and card lines 101/164 ("the realization hypothesis of the
  recession reduction (P7 of L167's proof)"), L205's proof line 77 ("the
  recession-reduction input, P7 of L167's proof").

**Which P7, and whether its content changed.** L167 is
`collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/` (before the
2026-09-05 move, `math/g0_cycles/L167_marf_no_decrease_certificate/`). Its
proof's P7 ("recession reduction"), lines 113-120 today, reads: "If a family
v_base + s d (s ranging over the naturals) of increment vectors is realized
by windows with arbitrarily large starts, then any R delta-valid above any n0
satisfies both (c, v_base) <= -delta and (c, d) <= 0 ...". The hypothesis is
the realization of the family by windows with arbitrarily large starts. The
proof file is identical from the initial commit to the 2026-07-29 state and
from the 2026-09-05 move to today; the move itself changed only the `name:`
header, the title line and the parent link. P7 is the only step called a
recession reduction in that proof (the word otherwise appears in the `desc:`
header and inside the K = 1 Farkas combination at line 192). L167's card
names the step "the recession reduction (_proof.md, P7)" at line 148 then
and line 140 today. L167's card is byte-identical between the initial commit
and the 2026-07-29 state; the later changes (tier 1 to 0 on
2026-09-17T20:31Z, standing prose, link rows, path header) touch no
`statement:` line and nothing about P7. L167's tier is not part of L199's
statement.

**Conclusion of the derivation.** Both texts name the same hypothesis of the
same lemma and assert the same thing about it. The only change is the form
of the reference: a dangling bare claim id, disambiguated at the time by a
corpus note and by the sentence's content, is replaced by the direct name.

## 2. Check of the report against the contract

- **Right texts extracted.** The report quotes both blocks verbatim from the
  named files; I compared its quotations with my extractions. It correctly
  dates the frozen copy (`updated: 2026-07-24T03:17:49Z`, tier 0) and the
  current card, and correctly identifies the rewording commit and date. Its
  claim that the frozen files are byte-identical to the initial commit's is
  confirmed by `cmp`.
- **Every difference found.** The report's word-level result (486 and 493
  words; one region, words 356-358 against 356-365; `L7` deleted, eight
  words inserted; all else re-wrapping) matches my diff exactly.
- **Resolutions supported by sources.** Every quotation I checked is
  accurate and at the stated location: the g0_cycles index passage and its
  `updated:` date; the ledger's lack of an L7 row at each named state; the
  whole-word L7 census at the initial commit (the report's list matches mine
  item for item); L167's P7 text and its line range; L167's card lines
  148/140; L200's card line 34 and proof line 72; the L204/L205 explicit
  forms; `wiki/anatomy.md` lines 219-222 on bare ids; the survival of the
  collision note at the 2026-09-05 state and its removal in the rewording
  commit; the UTC dates of every commit it names.
- **Attacked identity, not confirmed it.** The report considered the one
  competing referent the corpus offered (the prior registry's row L7) and
  ruled it out on content and on the corpus's own note; it diffed L167's
  proof across the visible history to test whether P7's content drifted; it
  searched for "Lemma 7" as another possible label; and it stated the
  residual caveat honestly (the history begins 2026-07-26, so a label
  history on L167's pages before that cannot be inspected) and explained
  why the caveat does not reach the verdict. The resolution rests on four
  independent grounds, not on the note alone.
- **Repository files only.** The files-read list names only repository paths
  with dates and line ranges. The report records that it did not read the
  original review's `report.txt` beyond lines a search surfaced and did not
  use the verify index's rewording disclosure (line 89), so its verdict does
  not lean on another record's conclusion about identity. No notes, chats or
  other readers' conclusions appear.
- **Nothing load-bearing missing.** The report checks every other clause of
  the statement (section 4), names the rule under which the old reference
  was defective, and separates the question asked from the observation it
  adds. The report is a focused review and carries no tier; it does not need
  the tier-1 report contract's checklist sections, and it states its scope.

Minor notes, none a defect: the report names commits by id, which private
run state may do; it has no section headed "independence", but it records
the independence facts (what was allowed, what was read, what was not used).

## 3. Exposure (points the report did not check, and what I found)

1. **Other strings containing "L7".** I searched the current corpus for
   internal labels that contain L7 but are not whole-word matches: L241's
   lemma label "OL7" (positive-hop dichotomy, door 1), L341's verify leg "L7
   NO-SKIP", L496's "L7 horizon push", L607's "L6/L7 witness", L620's
   repaired-statement report row "L7", and a lead's evidence label "L7 DIV*".
   All are internal labels of other pages' lemma lists or evidence legs; none
   is a realization hypothesis; of them only the L496 leg existed at the
   frozen time. No alternative referent.
2. **L167's statement across the whole visible history.** The report checked
   initial commit against today; I also checked the intermediate state
   (2026-07-29) and found L167's card byte-identical to the initial commit's
   there. The consumed premise's statement never changed.
3. **Standing law, outside the report's charge.** The report answers the
   question it was asked (meaning). Whether identity of meaning carries the
   tier-1 acceptance over a changed `statement:` field is a separate ruling
   under `wiki/verification.md` "Grading and claim standing" ("Any change to
   the `statement:` field makes the repaired statement a new frozen
   subject ..." in the paragraph on grade-conditioned corrections), "Exact
   subjects and durable evidence" (only path moves, whitespace and
   convention-9 identity edits count as mechanical maintenance) and
   `wiki/anatomy.md` "Verification legs" ("Never relabel a repaired statement
   as the subject of an earlier audit"). The card shows tier 1 with a
   disclosure, and the verify index's "Statement rewording after the audit"
   paragraph asserts mathematical identity. This grade confirms the identity
   but does not decide the standing question; the maintainers should rule
   whether an identifier-only repointing of this kind is an identity edit or
   a new frozen subject.

## 4. Files read

Dates are UTC. "Current" is the working tree of `main` read on 2026-10-02.
Historical states are named by the UTC date of the commit read with
`git show`/`git grep`, with the short id in parentheses for reproduction.

Current tree (2026-10-02):

- `wiki/verification.md` (lines 169-470: "Exact subjects and durable
  evidence", "Report contract", "Grading and claim standing"; section
  headings)
- `wiki/anatomy.md` (lines 268-284, 430-445; grep for "statement",
  "identifier")
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (whole)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof.md` (diffed
  whole against the frozen proof; lines 89-100)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_index.md.txt` (whole)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_proof.md.txt` (lines 84-96; diffed whole)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/provenance.json` (whole)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/_index.md` (whole)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/report.txt` (lines 1-60 and 230-310: header, dependency check, findings F1-F3)
- `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` (lines 100-140; grep for "recession"; diffed whole against the historical states)
- `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/_index.md` (grep for P7 and recession; diffed whole against the historical states)
- `collatz/lemmas.md` (rows L7 (absent), L167, L195, L196, L199, L200, L301)
- whole-word and substring searches for `L7`, "collision", "realization hypothesis", "reword" over `collatz/`, `wiki/`, `campaign/`
- `report.md` (beside this grade) (whole, after the derivation above)

Historical, initial commit 2026-07-26T03:37Z (2026-07-26):

- `math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` and `_proof.md` (`cmp` against the frozen copies)
- `math/g0_cycles/_index.md` (lines 773-784; frontmatter `updated:`)
- `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` (P7 at lines 113-120; diffed to the 2026-07-29 state)
- `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md` (line 148; diffed to the 2026-07-29 state)
- `math/lemmas.md` (L7 row count; "L7-style" count)
- `math/wall/wallb/d2_d3/L200_beyond_horizon/_index.md` (lines 32-37) and `_proof.md` (lines 70-74)
- `wiki/anatomy.md` (lines 217-224)
- whole-word `L7` census over `math/`, `wiki/`, `tools/`; "Lemma 7" search over `math/`

Historical, 2026-07-29 (2026-07-29, last state under the `math/` layout):

- `math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (diffed against the frozen copy; statement block identical, other fields differ)
- `math/g0_cycles/_index.md` (lines 769-794)
- `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` and `_index.md` (diffed to today)
- `math/lemmas.md` (L7 row count; rows L199, L200)
- whole-word `L7` and "realization hypothesis" searches over `math/`, `wiki/`

Historical, 2026-09-05T01:26Z (2026-09-05, the theory/research separation):

- whole-word `L7` search over `collatz/theory/g0_cycles/_index.md` and `collatz/theory/wall`

Historical, 2026-09-17T16:57Z (2026-09-17, last revision before the rewording):

- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (statement block compared to the frozen copy: identical)

Commit of 2026-09-17T18:18Z (2026-09-17, the rewording): message, file list, and
its diffs of the L199 card, the L199 proof and `collatz/theory/g0_cycles/_index.md`.

Git history listings: `git log` for the L199 card, its frozen copy and verify
index, and L167's card and proof; `git log --all --name-only` for any `L7_*`
directory (none).
