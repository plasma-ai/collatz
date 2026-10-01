---
name: theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/grade
title: Grade of the L48 refutation-charge whole-claim review
desc: |
  Grade of the L48 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, exact re-derivations of the conjugation-descent identity, the m
  = 3 mod-4 disjointness and the b = -1 threshold vacuity, reruns of the
  author evidence, the reviewer's legs and the five planted controls;
  grade PASS; tier 1 only under the accepted-together ordering rule (L47
  promoted first), no tier under the current reading.
tags: []
sources: []
created: 2026-09-18T05:20:00Z
updated: 2026-09-18T05:20:00Z
---

# Grade of the L48 refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing, received nothing, no web access.
- **Report graded:**
  `collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**; part (e) reported under two readings). Its
  independent code and transcripts are filed beside it in this folder.
- **Subject:** L48 (b-blindness theorem) frozen at revision `c031baa02`
  (`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a read-only
  worktree of that revision; paths
  `collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`
  (statement field, frontmatter, and the card body including its Standing
  prose), `.../_proof.md`, `.../evidence/_index.md`, `.../evidence/main.py`;
  premise statement field of L47 and the statement field of L20 at that
  revision; `collatz/standing.md` and `collatz/lemmas.md` rows L20, L47, L48.
  The worktree resolves the commit and `git status --porcelain` was empty
  before and after grading; nothing under it or under the main checkout
  was edited. The main checkout's HEAD is the same commit, so the frozen
  and live ledgers coincide at this grading.
  Grading date 2026-09-18 (UTC).
- **Grader read set beyond the subject:** `wiki/verification.md` (Independence
  and the assignment; Report contract; Grading and claim standing; Audit
  checklist; Collatz-specific), `wiki/anatomy.md` section Tiers; the report
  and its code folder; the frozen extraction folder of L48 (diffed
  against the frozen bytes: `_proof.md`,
  `evidence/_index.md`, `evidence/main.py` byte-identical; `statement.md`
  and `premises/L47_statement.md` match the frozen statement fields);
  `tools/core/words.py` (`word_affine`); the two retained L115 grade records
  under `L115_bounded_excess_fragments/evidence/verify/` for grading
  precedent and record format; and, for batch context only, the verdict line
  and subject header of the sibling L47 report (L47's grade is not filed;
  this grade does not grade L47).

## Grade: PASS

## 1. Contract check — every required part is present

| Part | Present | Where |
| --- | --- | --- |
| Subject block: role, independence facts, frozen revision, paths, claim scope and convention, code location and rerun instructions | yes | "Subject": full commit, extraction contents and their source paths, scope and both word-indexing conventions, the code folder with rerun lines, verbatim author-evidence rerun in both modes |
| Independence section: separation, allowed set actually read, subject unchanged, excluded communication or search exposure | yes | "Independence" (see section 2 for the rulings) |
| (a) Restatement preserving quantifiers, scope, convention | yes | "(a) Restatement": (i) scoped to the L47 construction, (ii) for every odd m >= 3, odd b, k >= 1 over classes of Z, (iii) with the cycle, the consequence sentence and the vacuity sentence |
| (b) Item-by-item checklist verdicts | yes | all seven canonical modes, the Collatz-specific 2-adic item, all twelve named patterns, and the two neighboring disciplines each carry an explicit verdict; inapplicable modes are marked |
| (c) Weakest steps re-derived (up to three) | yes | class-function and bijection; m = 3 mod-4 disjointness; b = -1 dip forces descent |
| (d) Strongest attack and why it failed | yes | the widest quantifier of (ii) attacked on a grid by two structurally different constructions; the (iii) consequence surface attacked as a claim (Finding 1) |
| (e) Dependencies with the reading used | yes | `standing.md` at c031baa02; L47 `proved / 0`, no stale mark; L20 classified as terminology; both current and prospective readings reported as the contract requires for a pending dependency |
| Attacks (serious, named, with outcomes) | yes | 14 attacks including a structurally disjoint reproduction (word-first inverse; negative representatives) and five planted controls |
| Numbered findings with severity and load-bearing status | yes | Findings 1-6 |
| Verdict spelled in full | yes | **refutation-failed** |
| Limitations | yes | seven items |

No part is missing, so the report is not void on form. Verdict words are
written in full throughout.

## 2. Independence check

Facts disclosed by the report: fresh-context session with no part in L48,
L47 or the cluster; read exactly the six extraction files, the two law pages
(anatomy at its Tiers section only), and under `tools/` the harness modules
plus `maps.py` and `words.py`; did not read the card body, any other card,
research page, `evidence/verify/` folder, review or grade, the ledger or the
live standing table; ran no tree search; sent and received no messages; no
delegation; the frozen subject stayed unchanged.

Rulings:

1. **`tools/core/maps.py` and `tools/core/words.py` read beyond the two
   imported names.** Non-contaminating. They are shared tooling, not corpus
   mathematics about L48 or author advocacy; the reviewer used them only to
   confirm that the statement's 0-indexed rho recursion is the corpus
   convention (`word_affine` accumulates `rho -> m rho + b 2^i` at odd step
   `i`, 0-indexed; I confirmed the same). Nothing in the attacks or findings
   depends on them.
2. **Assignment-side exposures** (the "L115 Finding 1 precedent", the
   remark that the (iii) gloss was "marked as a reading after the surface
   pass", the excluded L143/L571 citations, the batch order and L47's pending
   grade). The reviewer attributes each to the assignment text and read none
   of the underlying records. The batch order and pending grade are item 6 of
   the assignment contract and belong there. Naming a sibling grade as a
   precedent is procedural, not mathematical, content; it did not steer the
   report toward agreement (six findings filed, (e) reported failing under the
   current reading). Non-contaminating; assignment hygiene note in the
   conditions.
3. **Content test.** Nothing in the report could only have come from excluded
   material. The card's Standing prose (which describes an earlier
   unrecorded review with horizons k in {1, 2, 3, 6, 10, 12} and k = 999) was
   not in the extraction, and the reviewer's horizons (k <= 13 for four rigs,
   k <= 11 on the grid, j <= 3000, word length 16, n <= 20000) and its
   findings do not track it. The Standing prose's own marker ("a
   meta-statement about what survival-derived proofs can establish") is
   something the reviewer explicitly could not confirm — consistent with not
   having read it.
4. **Assignment defect, Finding 3:** the assignment promised
   `premises/L20_statement.md` and an L20 standing row; the extraction held
   neither. Resolved below (section 4): L20 is not a consumed row.
5. **Record accuracy:** the report states the interpreter as Python 3.13.12.
   Both the worktree's and the main checkout's `.venv/bin/python` report
   3.12.13; the two digits are transposed. Exact integer arithmetic makes the
   version immaterial to the mathematics; correct the line at filing.

I find no independence breach.

## 3. Mathematical core — what this grader checked

Nothing below was taken on trust from the report.

**Author evidence rerun** (claim directory, worktree `.venv` Python 3.12.13,
`PYTHONPATH` = worktree root, `PYTHONDONTWRITEBYTECODE=1`): `python main.py`
-> `ALL CHECKS PASS (18 checks)`, exit 0, 0.35 s; `python main.py --quick`
-> `ALL CHECKS PASS (18 checks)`, exit 0, 0.12 s. Both match
`evidence/_index.md` and the docstring; the full-mode counts are |S| = 2114
(m = 3) and 15320 (m = 5) at k = 16. `main.py` reads no files and recomputes
every object on each run.

**Reviewer legs rerun:** `repro.py` -> `ALL LEGS PASS`, exit 0;
`l47_recursion_crosscheck.py` -> `ALL OK`, exit 0. The five planted controls
under `planted/` are one-line edits of the frozen `main.py` (diffed:
identity involution; dip comparison flipped; cycle seed 3; no sign flip of b
in leg A; sign error in the b = -1 rho recursion); each fails exactly the leg
the report names (B, C, D, A, E) with exit 1. Every author leg A-E therefore
has a failing input.

**Own re-derivations (hand argument first, then exact code by a third route
— the canonical representative `s` itself, where the author walks `s + 2^k`
and the reviewer `s - 2^k` or solves the inverse bijection; code
`spotcheck.py` beside this grade, 17 checks, exit 0):**

1. *Conjugation identity and its descent to classes — the whole of (ii).*
   For n even, -n is even and T_{m,-b}(-n) = -n/2 = -T_{m,b}(n); for n odd,
   -n is odd and T_{m,-b}(-n) = (-mn - b)/2 = -(mn + b)/2. Parity is
   preserved by negation, so by induction along the orbit the length-k word
   of -n under T_{m,-b} is the word of n under T_{m,b}, and survival is a
   function of the word and m alone. Class function: n == n' (mod 2^k),
   k >= 1, forces one parity, hence one branch, and T(n) - T(n') is
   (n - n')/2 or m(n - n')/2, both == 0 (mod 2^{k-1}); induction gives the
   first k parities equal, with no use of positivity, so S_{m,b}(k) is a
   well-defined set of classes of Z. The class of -n is (-s) mod 2^k, which
   is (ii)'s set identity; equal counts follow. Checked on
   m in {3,5,7,9}, b in {1,3,5} vs -b, k <= 11 (grid), three representatives
   per class for the class-function property, and the conjugation on
   |n| <= 3000. The bijection is indeed not needed for the set identity
   (Finding 4 confirmed).
2. *The m = 3, k >= 2 disjointness.* nu_3(1) = 1 and nu_3(2) = 2 (3 > 2;
   3 < 4 < 9), so survival through level 2 forces v_1 = v_2 = 1: s odd and
   (3s + b)/2 odd, i.e. 3s + b == 2 (mod 4). With 3^{-1} == 3 (mod 4):
   b = +1 gives s == 3, b = -1 gives s == 1 (mod 4). A level-k survivor
   reduces mod 4 to a level-2 survivor (class function plus survival
   through k implies survival through 2), so the two sets sit in different
   classes mod 4 for every k >= 2. At k = 1 only a_1 >= 1 is required and
   both sets are {1}; nu_5(2) = 1, so the m = 5 sets are both {1,3} at
   k = 2 and intersect at every k = 2..13 (checked per level; nesting
   S(k) mod 2^j subset of S(j) confirmed for all j < k <= 13, four rigs, which
   is what makes the author's single k = 16 check imply the levels below).
3. *b = -1 threshold vacuity.* The prefix identity
   T^j(n) 2^j = m^{a_j} n + rho_j with rho_{i+1} = m^{v_i} rho_i + v_i b 2^i
   follows by one induction step on each branch (v_i = 0: rho unchanged,
   a unchanged; v_i = 1: multiply by m, add b 2^i). For b = -1 every
   increment is <= 0 and every multiplier > 0, so rho_j <= 0. At a dip level
   (d = 2^j - m^{a_j} > 0), T^j(n) < n iff rho_j < d n, true for n >= 1.
   The T_{3,-1} orbit 5 -> 7 -> 10 -> 5 never falls below 5, so it never
   dips, i.e. 3^{a_j} > 2^j for all j; independently, its word is
   (1,1,0)^inf with a_j = j - floor(j/3), and 9^t > 8^t, 3 9^t > 2 8^t,
   9^{t+1} > 4 8^t cover the three residues (checked to t = 1500; the
   inequalities are a proof). Checked the prefix identity on
   |n| <= 200, j <= 10, m in {3,5,7}, b in {+-1,+-3}; rho <= 0 on all words to
   length 14; dip-forces-descent for 1 <= n <= 30000 under (3,-1). For
   n <= 0 the descent sentence fails (n = 0 dips at j = 1 to 0; n = -1 dips
   at j = 2 to -1), which is Finding 5's content.
4. *Well-definedness of the L47 construction as definitional material.*
   nu_m(j+1) - nu_m(j) in {0,1} (since m^{nu_m(j)+1} >= 3 m^{nu_m(j)}
   > 3 2^j > 2^{j+1}); checked for odd m <= 21, j <= 200. So the driving word
   s and the matrix recursion are well-defined without any unproved L47
   assertion. The b-free recursion g_1 = (1,0,...), g_{j+1} = M_{s_{j+1}} g_j
   gives N_m(k) equal to the class counts for m in {3,5,7}, b in {1,-1,3},
   k <= 12 by my own implementation (L47(iii)'s bridge, the only L47 fact
   beyond definitions that L48(i)'s count sentence could be read to use).

**Findings, as assessed by the grader.** Finding 1 ((iii)'s consequence
sentence has an undefined quantifier domain and "decide" overstates):
confirmed as a wording defect. The argument blocks any inference "property P
of the m = 3 survival data => every positive orbit of T_{3,b} reaches 1"
valid for all odd b, because P transfers to (3,-1) where the orbit of 5
misses 1; it does not block a survival-only disproof. The card's own
Significance and Standing prose (outside the reviewer's read set) read the
sentence as being about what survival-derived proofs can "establish", i.e.
the direction the argument supports, and label it a meta-statement, not an
orbit statement. Nothing in the sentence is false; it is imprecise, and its
exact content is the reviewer's restatement. This differs from the L115
precedent, where the literal reading of the defective parenthetical was
arguably false. Finding 2 ("machine-checked, k = 2..13" vs a single k = KSET
check): confirmed from `main.py` leg C; the fact is true and implied by
nesting from k = 16 (full mode; quick mode reaches only k = 11), and the
reviewer's leg 6 checks each level 2..13 — once that leg is filed under
`evidence/verify/`, the repository retains a machine check at exactly the
stated levels. Finding 3 (L20 extraction missing): resolved in section 4.
Finding 4 (bijection cited, not used): confirmed. Finding 5 (positivity
implicit): confirmed with witnesses n = 0, -1; the sentence's "threshold"
language is L20's, whose statement fixes the domain Z_{>=1}, so the intended
reading is determinate; a qualification belongs on the card. Finding 6 (two
word indexings): confirmed harmless; a_j is the same partial sum either way.

The reviewer's verdict **refutation-failed** is warranted by what I checked:
every mathematical sentence of (i), (ii) and (iii) is proved by the frozen
proof as re-derived above, the finite m = 5 claim holds at each stated level,
and no attack — the reviewer's fourteen or mine — produced a counterexample
or an unproved load-bearing step.

## 4. Dependency reading at grading

`collatz/standing.md` at c031baa02 and the live ledger at the main
checkout's HEAD (the same commit) both read: L47 `proved | 0`, L48
`proved | 0`, L20 `proved | 0`; no stale marks. The card's `depends_on` is
`[L47]`.

- **L47.** Consumed as definitional material by (i) and (iii) (the objects
  nu_m, s, M_0, M_1, g_j, N_m(k) and the survival predicate), whose
  well-definedness I confirmed without L47's unproved assertions (section 3,
  item 4); consumed by the proof of (ii) for the class-function property,
  which the frozen proof delegates to "L47 step 4" rather than proving, and
  which the reviewer and I each re-derived in a few lines. The count sentence
  of (i) concerns N_m(k) as defined (b-free by construction) and, read as the
  class count, is covered for b = +-1 by (ii) itself. The assignment
  classified L47 as load-bearing, the card declares it, and the proof of (ii)
  cites it for a step it does not prove; I therefore treat L47 as a consumed
  row for (ii) under part (e), and resolve it by the contract's rule for
  separate reports accepted together (below). The reviewer's Reading 1 /
  Reading 2 split is correct.
- **L20.** Not a consumed row. The statement names L20 as the home of the
  descent-threshold formulation; the proof's vacuity argument is
  self-contained and stands on its own (section 3, item 3). L20's statement
  at c031baa02 (shortcut map on Z_{>=1}, step data (3,+1) only, D_k regular)
  contributes no premise. The missing extraction (Finding 3) cost no
  coverage. Its tier is immaterial to (e).

**Applicable reading.** L47's own refutation-charge review is in the same
batch (its report exists with verdict refutation-failed; its grade is not
filed at this grading). Under the contract, for separate reports accepted
together a citation satisfies (e) exactly when the cited claim's report
passes and the cited claim is graded and promoted first, with the order
recorded on both cards. So the reading applicable at integration is fixed by
L47's grade: **as of this grading it is Reading 1** (L47 tier 0, no tier for
L48); it becomes Reading 2 only when L47's grade is PASS and L47 is promoted
to tier >= 1 with no stale mark before L48 is touched.

## 5. Grade and tier

**Grade: PASS.** The report meets every part of the contract, its
independence stands under the rulings in section 2, and its verdict
**refutation-failed** is confirmed by my own re-derivations, the evidence
rerun and the planted controls. No defect in the claim's mathematics and no
gap in the review's coverage was found.

**Tier asserted: tier 1, effective only under the accepted-together ordering
rule.** This PASS is the tier-1 acceptance for L48 at revision c031baa02 if
and only if, at integration, L47's review is graded PASS and L47 stands at
tier >= 1 with no stale mark in the live ledger, having been promoted first,
and the L48 paths named above are byte-identical to c031baa02
(`git diff c031baa02 HEAD -- collatz/theory/models_computation/L48_b_blindness_theorem`
empty). Under the current reading (L47 at tier 0), **no tier is conferred**:
L48 stays at tier 0 with this record retained (verdict refutation-failed on
the mathematics; part (e) unsatisfied by a tier-0 load-bearing citation).
This grade does not grant the prospective reading; it names the fact that
selects the reading and the outcome under each.

## 6. Conditions

1. **Ordering (decisive for the tier).** File and promote L47 first; then
   record on the L48 card the tier-1 standing citing this grade, the report
   and revision c031baa02, and record the L47 -> L48 order on both cards.
   If L47's grade is not PASS, record this review and grade on the L48 card
   with no tier (tier 0, author-recorded), as in section 5.
2. **Consequence-surface qualification (Finding 1), required at filing
   whichever branch of condition 1 applies.** Keep the frozen statement
   bytes; in the card's standing prose, next to the tier record, state the
   exact verified content of the (iii) consequence sentence — every function
   of the L47 survival data is b-independent, and T_{3,-1} has a positive
   never-dipping cycle that misses 1, so no property of that data can imply
   "every positive orbit of T_{3,+1} reaches 1" by an inference valid for
   all odd b — and that "decide" is to be read as "establish" (a survival-only
   disproof is not excluded by this argument). If the owner instead edits the
   statement field, that is a new frozen statement: the standing line must
   then say the current text is not the reviewed text and that the edit
   narrows the sentence.
3. **Positivity qualification (Finding 5).** State on the card that "a first
   coefficient dip forces descent" holds for n >= 1 (the threshold layer's
   domain; the proof already says so), with n = 0 and n = -1 as the boundary
   witnesses on Z.
4. **Preserve the independent legs.** Copy `work/repro.py`,
   `work/repro_lib.py`, `work/l47_recursion_crosscheck.py`, their recorded
   outputs, and the five `work/mutants/` files with their `.out` transcripts
   under the claim's `evidence/verify/` beside the report; add
   `grader_work/spotcheck.py` and `spotcheck.out` beside this grade. The
   filed `repro.py` leg 6 is the per-level machine check of the m = 5
   intersection at k = 2..13 that the statement describes (Finding 2); say so
   in the standing prose rather than editing the statement. Rerun lines: from
   the verify folder, `python3 repro.py`; `python3 l47_recursion_crosscheck.py`;
   mutants need the repository root on `PYTHONPATH` and are expected to exit 1.
5. **Record hygiene.** At filing, correct the interpreter line in the report's
   subject block to the version actually run (3.12.13 in both checkouts), keep
   reviewer and grader identified by role and model only, write the verdict
   words in full, and replace the card's Standing description of an earlier
   unrecorded review (which "warrants no tier") with this filed record;
   reconcile the Roadmap's "Tier 1: needs a record filed" item in the same
   change. Regenerate the ledger and standing table (`collatz ledger`), then
   run the wiki update and lint on all three roots.
6. **Assignment hygiene (for future commissions).** Supply every premise file
   the assignment promises (here `premises/L20_statement.md` and L20's row
   were missing), and do not name sibling grades as precedents in a blind
   review's assignment; the ruling here is that the exposure was procedural
   and non-contaminating, but it is avoidable.
