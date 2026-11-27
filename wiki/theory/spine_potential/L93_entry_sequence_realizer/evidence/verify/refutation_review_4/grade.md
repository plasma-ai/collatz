---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/grade
title: 'L93 Grade: Refutation-Charge Whole-Claim Review'
desc: |
  PASS grade of the L93 refutation-charge whole-claim review as of
  2026-11-11T00:49:26Z by a fresh-context session (Claude Opus 5.5):
  filing, assignment, contract and independence checks, reruns of the
  reviewer's programs and the author evidence, and a third-route check of
  (V1)-(V4) and the realizer with five planted controls; verdict
  refutation-failed warranted; tier 1 accepted under conditions C1 to C3,
  with optional corrections R1 to R4 outside the statement field.
tags: []
sources: []
created: 2026-11-11T02:59:51Z
updated: 2026-11-11T02:59:51Z
---

# L93 Grade: Refutation-Charge Whole-Claim Review

**Grade: PASS. Verdict graded: refutation-failed. Tier 1 accepted, under
conditions C1 to C3 in section 10.**

`docs/verification.md` "Independence and the assignment" says that for tier 1, a
PASS grade on a whole-claim review under a refutation charge, with the verdict
refutation-failed, is itself the acceptance. This grade is that acceptance. The
card records the tier and cites this grade. It asserts no tier of its own.

## Grader and date

- **Grader.** The grader, a fresh-context session (Claude Opus 5.5), given only
  its own grading assignment. The grader is not the claim's author, the
  preparer or the reviewer, and exchanged nothing with any of them. The grader
  is not blind, as the role requires. It did not read any earlier review or
  grade of L93, or the card's own standing text.
- **Date.** 2026-11-11 (UTC).

## What was graded

- **Report.** `report.md` in the review folder that will be filed as
  `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/`,
  with `independent_check.py`, `negative_controls.py`,
  `author_mutation_probe.py` and their `.out` files. Also graded: the
  commissioner's `filing_note.md` and the reviewer's returned record
  `reviewer_return.json`.
- **Subject.** The nine repository-relative paths in the report's Subject
  block, frozen 2026-11-11T00:49:26Z (UTC).
- **Contract.** `docs/verification.md` and `docs/anatomy.md` at the pinned
  revision named in assignment section 3. The live ledger is
  `wiki/standing.md` on the default branch.

## Read set

- The assignment, every file of the frozen extraction, and every file of the
  review folder.
- The reviewer's scratch folder, searched only for the paths its programs
  read.
- At the pinned revision: `docs/verification.md`, `docs/anatomy.md` and
  `docs/approach_vetting.md`, read to check the assignment's verbatim blocks.
  Also read: `tools/__init__.py`, `tools/core/__init__.py`, and a name search
  of the `tools/`, `tools/core/` and `tools/cli/` modules.
- At the pinned revision, by program only: each subject file's source, for a
  byte comparison with the extraction. The program prints match flags, never
  text outside the cut.
- On the default branch: the header of `wiki/standing.md` and the rows of L26,
  L37 and L62, read at 2026-11-11T01:59:12Z (UTC). L93's own row was not read.
- Not read: any earlier review or grade of L93, the card's standing, status,
  history or roadmap text, and the preparer's `prep/` tooling.

## 1. The filing of report.md

**Finding.** `report.md` equals the reviewer's returned text exactly
(`commission_check.py`, filing leg). The filed file is the text between the
lines `===== BEGIN report.md =====` and `===== END report.md =====` in the
`problems` field of `reviewer_return.json`, ending in one newline. The returned
`verdict` field reads refutation-failed, and the returned file list is exactly
the six programs and outputs on disk.

**Ruling: the filing does not affect the record's validity.**

- The commissioner's step was a mechanical copy, and the filing note discloses
  it. The grader verified the copy byte for byte. The commissioner added
  nothing to the report's content.
- The report's computational claims do not depend on the copy. The reviewer
  wrote its programs and outputs directly, and they rerun byte for byte
  (section 5).
- The reviewer did not work around the refused write. That is consistent with
  its read and write rules.
- The provenance of `reviewer_return.json` rests on the commissioner's
  statement that it is unchanged. Its summary, verdict and file list agree
  with the report and the folder, so nothing suggests it was altered.

**Filing hygiene.** This does not affect validity.
`docs/verification.md` "Exact subjects and durable evidence" requires roles
rather than names and keeps message transcripts out of the durable record. The
filing note names the commissioner by an agent name and quotes the refusal
message of the reviewer's environment. `reviewer_return.json` is a returned
message with operational notes. Recommendation: in the filed note, call the
commissioner "the commissioner" and reduce the quote to "the reviewer's
environment refused the file write". Leave `reviewer_return.json` out of the
filed folder, since this grade records the equality. If it is left out, the
filing leg of `commission_check.py` becomes historical: it read the text of
2026-11-11.

## 2. The assignment against the exclusions

**Ruling: the assignment meets the rule, and no excluded material was
supplied.**

- It carries items 1 to 6 of the assignment list. Item 7 is correctly marked
  as not applicable.
- Every block it labels verbatim matches the pinned docs: Appendices A to D,
  the section 8 exclusions, and the three section 1 verdict paragraphs.
- Every extraction file equals its manifest cut at the pinned revision. The
  statement block is complete, and the three travelling paragraphs are whole.
- The rerun stand-in is faithful. At the pinned revision, only
  `tools/core/harness.py` defines `Checker` and `evidence_parser`.
  `tools/core/__init__.py` and `tools/__init__.py` re-export them by star
  imports, and no later module rebinds either name.
- The ledger list is complete. The L-numbers in the L93 subject files are
  exactly L26, L37 and L62, besides L93 itself.
- Including the infinite-boundary paragraph is proper. It is scope text: it
  says what the dual-contract clause does and does not claim. It is not
  standing, status, history or roadmap text, and without it that clause would
  be underspecified.
- The assignment supplies none of the author's plans, narrative or advocacy,
  no sibling verdict, and no content of any earlier review.

Three remarks go slightly beyond the bare cut. Under the content test, each is
**immaterial**:

1. Section 3 describes the infinite-boundary paragraph as stating "what the
   statement's dual-contract sentence does and does not claim". The paragraph
   gives the same reading on its own, through its heading ("stated exactly")
   and its sentence "About divergence only ONE direction is claimed". The
   report's F1 analysis quotes the paragraph, not the assignment. The reviewer
   still attacked the strong reading and filed a witness, so the charge was
   not weakened.
2. Section 2 reports the card's `depends_on: []` line and labels it the
   author's declaration, not relied on. The report's part (e) rests on reading
   each citation site in the proof. The grader confirms that reading
   (section 8).
3. Section 3 names the source branch. Sections 3 and 5 reveal that earlier
   verification records exist, through the target folder name and the retained
   frozen copies. No content, verdict or attack from them was supplied, and
   nothing in the report could only have come from these facts. Future
   assignments should leave out the branch name and the count of earlier
   records.

## 3. The report contract

**Ruling: every part is present and adequate.**

| Contract part | Grader's assessment |
| --- | --- |
| Subject block | The reviewer is identified by role, as fresh-context, blind and isolated, with the model. The block gives the nine paths with excerpt scopes, the freeze date and UTC time, the claim scope (the whole claim, side clauses included) and the convention (it notes that v(n) is not defined in the statement). It points to the independent reasoning, the code location and per-program rerun lines, and says how the code was run against the extraction. It carries no commit, tree or blob id and no hash. |
| Independence section | It covers separation from authorship, the material allowed and actually read, the frozen subject unchanged (mutations only on copies), the stand-in rerun route, and exposure. The exposure part names the two standing context items and says neither carried mathematical content. |
| (a) Restatement | It is in the reviewer's own words and keeps every quantifier, the convention, the realizer's side clauses, the dual contract, the stage-2 tag and the three paragraphs. |
| (b) Checklist verdicts | All 7 canonical modes, all 12 named patterns and the Collatz-specific item each have an explicit verdict. "Verifier quotations are claims" is correctly assigned to the grader or integrator. Both neighboring disciplines are reported. |
| (c) Weakest steps | Three steps are re-derived in the reviewer's own words: (V1) reaching Z_2; exact entries, exits and the d_1 = 0 edge; and the infinite-boundary and dual-contract sentences. Section 6 corrects one counting sentence in step 3; the correction does not affect the verdict. |
| (d) Strongest attack | The attack is on "INTEGRALITY ... linked to divergence". It has two exact witnesses and a clear reason why the frozen statement survives. The reviewer adds its own proposition for stage-1 connectors. |
| (e) Dependencies | Each cited row is checked against the proof. The frozen and live readings are both recorded with the live UTC time, and no row is consumed. |
| Verdict | **refutation-failed**, spelled in full everywhere it appears. |
| Durable evidence | Three programs. Each states what it checks, is deterministic, uses only the standard library and exact arithmetic, exits nonzero on failure and has a rerun line. Witnesses are computed in code, so there are no separate inputs. Scratch work stays unfiled. |

## 4. The independence record

**Ruling: independence is established, and no exposure occurred.**

- The organization's general agent instructions, which the grader also
  received, contain no L93 or Collatz mathematics.
- The reviewer's scratch programs read only files in the reviewer's own
  folder.
- The report names no person, agent, session or tool harness, and no file in
  the review folder carries a commit id or hash.
- **Timing of the live reading.** The assignment asked for the live reading at
  verdict filing. The report records it at 2026-11-11T01:25:58Z, and the
  folder's file times show that `independent_check.py` last changed a few
  minutes later. This is immaterial. The two commands print only the three
  premise rows. Those rows carry no L93 content, and they match both the
  frozen reading and the grader's later reading.

## 5. Reruns

All runs used nice 10 and `python3 -I`, against the extraction. `main.py` ran
through the assignment's stand-in, which section 2 shows is faithful to the
repository import. Results are in `rerun_reviewer.out`.

| Program | Result |
| --- | --- |
| `independent_check.py` | exit 0, 34 of 34 checks; output equals the filed `.out` byte for byte |
| `negative_controls.py` | exit 0, 4 of 4 controls caught; output equals the filed `.out` |
| `author_mutation_probe.py` | exit 0; baseline and `-O` pass 19 of 19 checks; the c = v_1 mutant fails 5 checks and the interior +1 mutant fails 1; output equals the filed `.out` |
| author's `main.py` | exit 0, 19 of 19 checks with `--quick`, by default and under `python -O`; about 0.1 s per run, so "under a second" holds |

The evidence index's rerun line is `uv run --no-sync python ...` from the
repository root. Through the faithful stand-in, it gives the result it states.

## 6. The grader's own tests of the attacks and weakest steps

`math_check.py` (20 checks, all pass) builds each exact-word class by a third
route. It composes the inverse branches y -> (2^v y - b)/a from the last letter
back, mod 2^{e+1}. The author lifts by brute force, and the reviewer solves one
forward congruence. `math_check_controls.py` plants five defects, and each
makes the matching check record a failure; an exception does not count. The
outputs are in `math_check.out` and `math_check_controls.out`.

**6.1 (V1), and its reach to Z_2.** The proof's step is correct. On the
exact-u' class C mod 2^{e'+1}, the map n -> n_{L-1} = (a^{L-1} n + rho)/2^{e'}
is well defined from classes mod 2^{e'+u_L+1} to odd classes mod 2^{u_L+1}.
Two distinct subclasses differ by t 2^{e'+1+s} with t odd and
s <= u_L - 1. Their images then differ by t a^{L-1} 2^{1+s}, which is nonzero
mod 2^{u_L+1}. Both sides have 2^{u_L} classes, so the map is a bijection. The
condition v(n_{L-1}) = u_L picks exactly one odd class mod 2^{u_L+1}, and it
excludes a n_{L-1} + b = 0. Every step is a congruence between odd 2-adic
integers, so the argument holds verbatim in Z_2, as the proof's preface says.
ENTRY needs exactly this. The grader checked (V1) by set equality on 120 maps,
including a = +-1 and maps with a | b (3840 cases). (V2) and (V3) were checked
exhaustively on every pair of distinct odd x, y in [-255, 255] on seven maps
(228480 pairs). That includes 2036 pairs where one orbit hits a x + b = 0, so
one valuation is infinite. (V4) and its sharpness were checked on 28132 cases.

**6.2 Exact entries, exits and the d_1 = 0 edge.** The grader agrees with the
report. Since Syr^{m_i P}(x_W) = x_W, (V2) gives
x_{q_i} - x_W = a^{m_i P}(x_{p_i} - x_W)/2^{m_i sigma}. So
v2(x_{p_i} - x_W) = m_i sigma + v2(x_{q_i} - x_W). The one-block form of (V3)
then gives exit v_1 and interior entry m_i sigma + v_1. At d_1 = 0 the proof's
sentence "p_i < q_i" is false at i = 1, but no step uses it (F2). The grader
recomputed the witness: class 505 mod 512, entries (1, 7), exit 1. It also ran
the theorem on 24 maps with a in {-7, -1, 1, 3, 9, 11}; all but two are
outside the reviewer's realizer battery. The runs used 2256 expanding and 3360 non-expanding
(word, schedule) pairs, and every clause held. The non-expanding runs confirm
F10: the proof never uses a^P > 2^sigma.

**6.3 The strongest attack (F1).** The grader confirms the witness and the
report's ruling. On Syr_{3,-1} with V = (1), x_W = 1. With d_i = i and gap
word (1), the integer 1 lies in every nested class, and its orbit is the fixed
point 1. The case V = (1, 2) with gap word V gives the 5 -> 7 -> 5 cycle. So
the reading "a positive integral limit has a divergent orbit" is false for
generalized schedules. Note that Syr_{3,-1} satisfies a > 0 and a + b > 0.
The infinite-boundary paragraph, headed "stated exactly", fixes the claim as
"such an integer, if one exists, is an orbit with unbounded re-entry depth at
x_W". The witnesses satisfy that claim, since every entry depth is infinite.
This is a wording defect in the statement field, not a disproof of the frozen
statement.

The grader re-derived the reviewer's stage-1 proposition, and it holds. Take
an integer orbit that is not eventually periodic. It visits each integer at
most once, so |x_k| -> infinity. Now take an eventually periodic orbit whose
entry depths are unbounded. Its tail takes finitely many values, so one of
them is x_W. From that block on, its word is V repeated. For a later run i
with m_i >= 1, the letter at q_i equals the letter at q_i - P. That position
is phase 0 of run i, with letter v_1. But the stage-1 connector there is
v_1 + 1, a contradiction. This proposition is not part of L93 and carries no
tier (C1).

**6.4 The converse ("read off its own itinerary").** This is true, with one
detail the paragraph leaves implicit. The integer's first deep entry may come
after block 0. The read-off schedule absorbs that prefix by taking d'_1 = 0,
so m_1 = 0 and the first run is empty. The prefix then becomes the first gap
word. Later runs come from a subsequence of entries with increasing,
non-overlapping forced runs, which (V4) supplies.

**6.5 Correction to the report's step 3 ("generically is not").** The report
says that "all but countably many of the uncountably many schedules" give
non-integral limits. That is true when counting distinct limits or stage-1
schedule words. It is false when counting generalized schedules. On
Syr_{3,-1} with V = (1), every generalized schedule whose gap words are runs
of 1s has limit 1. Choosing each gap's length freely gives uncountably many
such schedules; `math_check.py` checks 16 of them. The frozen parenthetical
"(and generically is not)" is unquantified, and it is true counted by limits:
the map from infinite words to limits is injective, and only countably many
limits are integers. So the report's checklist verdict on "almost all"
upgraded to "all" stands, on the corrected argument. Neither the verdict nor
any finding changes.

**6.6 The Conventions side clause (extends F4).** The sentence is "For
|a| >= 3, expanding words exist inside every residue class". Read as "x_W lies
in the class", it is false for classes whose modulus has an odd part. If a
prime p divides a but not b, then x_W = b 2^{-v_P} (mod p), which is never 0.
For example, on Syr_{3,1} no periodic point lies in the class 0 mod 3. The
grader checked this on 2951 expanding cases on 7 maps. Read as "the class
holds integers that follow some expanding W for many periods", it is true for
every class mod 3 * 2^k: take the reviewer's 2-adic construction and choose
the residue mod 3 by the Chinese remainder theorem (279 cases). The sentence
is outside the statement field, is declared not load-bearing, and no step uses
it, so this does not refute the claim. Correction R2 in section 10 scopes it.

## 7. Findings and what the record warrants

None of the findings below refutes the frozen statement, and none is an
unproved load-bearing step. The grader concurs with every reviewer finding
F1 to F10, and adds G1 and G2.

| Finding | Where | What the record warrants |
| --- | --- | --- |
| F1 "linked to divergence" | statement field, dual contract | Accepted only in the infinite-boundary paragraph's exact sense; the strong reading is false (witness in 6.3). Statement wording cannot be repaired under this acceptance (C1, C2). |
| F2 "p_i < q_i" false at d_1 = 0 | `_proof.md`, realizer proof | An unused false sentence; correct by R1 or disclose (C3). |
| F3 "a sound obstruction must read ..." and "Stage 2 open" | statement field | Commentary, not a mathematical proposition. Finite mixed-word chaining is already realizable by (V1). No action is required for this acceptance. |
| F4 and G2: side clause on every residue class | Conventions | The L62 attribution does not support general \|a\|; the clause is false under the x_W reading for moduli with an odd part. Not load-bearing; correct by R2. |
| F5 gap paragraph silent for a first letter below v_1 | infinite-boundary paragraph | True but incomplete; optional R3. |
| F6 v(n) undefined in the statement; the map stops at -b/a | statement field | v(n) = v2(an + b) as the proof and L37's statement use it. No clause is affected. Statement wording cannot be repaired under this acceptance (C2). |
| F7 "the evidence tables report exact values" | Scope paragraph | The frozen `main.py` prints no tables. The integrator checks whether any committed evidence prints them, and if none does, corrects the sentence. |
| F8 mutation (b) rationale false; `--quick` battery cut undocumented | `main.py` docstring | Evidence description only; optional R4. |
| F9 decorative parts of the author's harness | `main.py` | Mutation (a) and parts of `run_ok` cannot fail on their own; the realizer legs can fail (probe). The proof carries the claim. No action is required. |
| F10 the expanding hypothesis is unused by the proof | statement and proof | Observation; harmless. |
| G1 counting sentence in the report's step 3 | report, (c) step 3 | Corrected in 6.5; the parenthetical holds counted by limits. |
| G2 the side clause under the x_W reading | Conventions | See 6.6 and F4. |

## 8. Dependencies

**No ledger row is consumed. The proof's validity does not rest on L26, L37
or L62.**

- L26 is cited for attribution only. The affine window form is derived inline
  for general odd (a, b), and the grader re-checked that derivation.
- L37 is context and comparison only.
- L62 is cited only in the Conventions side clause, which is not load-bearing
  (6.6).

| Row | Frozen reading | Reviewer's live reading (2026-11-11T01:25:58Z) | Grader's live reading (2026-11-11T01:59:12Z) |
| --- | --- | --- | --- |
| L26 | proved, tier 1, no stale mark | proved, tier 1, no stale mark | proved, tier 1, no stale mark |
| L37 | proved, tier 0, no stale mark | proved, tier 0, no stale mark | proved, tier 0, no stale mark |
| L62 | proved, tier 0, no stale mark | proved, tier 0, no stale mark | proved, tier 0, no stale mark |

No grade is pending, so no premise promotion order applies. The tier-0
standing of L37 and L62 does not fail part (e), because neither is consumed.

## 9. "Verifier quotations are claims"

**This grade does not make that check.** The grader's read set excluded the
card's standing text, and the frozen extraction holds no verifier quotation.
The integrator makes the check when writing the card's standing. Every
sentence there that characterizes this review must match this report and this
grade. In particular, it must give the verdict as refutation-failed, written
in full. It must name the reviewer and the grader by role and model, and it
must disclose F1 as C3 requires.

## 10. Grade, acceptance and conditions

**PASS.** The reviewer's verdict, **refutation-failed**, is warranted. The
whole contract is met, and the independence record is clean. This PASS grade
is the tier-1 acceptance of L93 under `docs/verification.md`, subject to
these conditions:

- **C1 (reading of the dual contract).** The acceptance covers "INTEGRALITY
  question is one-directionally linked to divergence" only in the
  infinite-boundary paragraph's exact sense: a positive integer in an
  intersection is an orbit with unbounded re-entry depth at x_W. The reading
  "a positive integral limit has a divergent orbit" is not accepted. It is
  false for generalized schedules (Syr_{3,-1}, V = (1), gap word (1),
  n_infty = 1). The reviewer's stage-1 proposition, that an integral stage-1
  limit has |x_k| -> infinity, is not part of L93 and has no tier. It would
  be a new claim with its own verification.
- **C2 (the statement field stays frozen).** Under
  `docs/verification.md` "Grading and claim standing", any change to the
  `statement:` field makes a new frozen subject, which this grade does not
  cover. That includes rewording "divergence" (F1) and defining v(n) (F6).
  Such a change needs a fresh blind review.
- **C3 (card disclosure).** The card's standing cites this grade and the
  report by path. It names the reviewer and the grader by role and model, and
  discloses F1 with its witness. It also either discloses F2 or applies R1.

**Premises.** No premise is consumed, so no promotion order applies.

**Optional corrections outside the statement field.** Each of these is
outside the `statement:` field. If made exactly as written here and disclosed
on the card as a place where the current text differs from the reviewed text,
it leaves this acceptance in force. A different wording needs a new grade.

- **R1** (`_proof.md`, F2). Replace "Ordering: p_i < q_i < p_{i+1} = q_i + 1."
  with "Ordering: p_i <= q_i < p_{i+1} = q_i + 1, with p_1 = q_1 exactly when
  d_1 = 0."
- **R2** (`_index.md`, Conventions, F4 and G2). Replace "For |a| >= 3,
  expanding words exist inside every residue class (supplied by L62's word
  constructions; existence context only, not load-bearing here)." with "For
  |a| >= 3, for every odd r and k >= 1 some expanding word has
  x_W = r (mod 2^k): take the first blocks of the v-word of a member of the
  class, with at least k - 1 evens, and append letters 1 until a^P > 2^sigma
  (existence context only, not load-bearing here)."
- **R3** (`_index.md`, infinite-boundary paragraph, F5). After "and the exit
  depth 2, not 1)." insert "When the first letter is g < v_1, the entry is
  exactly m_i sigma + g and the exit exactly g, so exactness fails there too."
- **R4** (`main.py` docstring, F8). Replace "(which never breaks the match,
  so no genuine exit occurs)" with "(the exit is then no longer exactly v_1:
  on V = (1, 2) the match breaks one block later, at exit depth 2)". After
  "every word of length <= 3 over letters {1, 2, 3}" insert " (the first 12
  of these 39 under --quick)". No check changes.

## Programs and rerun lines

Each program states what it checks, is deterministic, uses only the standard
library and exits nonzero on failure. Each `.out` file beside a program holds
its printed output and carries no evidentiary weight. All four were run in the
workspace at nice 10 with `python3 -I`.

- `commission_check.py` checks the commission: extraction fidelity, the
  ledger list, the verbatim blocks and the filing. It reads the repository
  only through `git show`, takes the revision from the extraction's manifest,
  and prints no revision. It needs the commissioning folder (assignment,
  extraction and review), so it is a commission-time check. Rerun:
  `python3 commission_check.py <repository> <L93 commissioning folder>`.
- `rerun_reviewer.py` reruns the reviewer's three programs and the author's
  `main.py`. From the repository root after filing, with `<V>` the review
  folder and `<G>` this folder, rerun:
  `python3 <G>/rerun_reviewer.py <V> wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py tools/core/harness.py <scratch dir>`.
  Against the extraction it ran with the extraction's `main.py` and
  `harness.py` and a work folder that was deleted afterwards.
- `math_check.py`: `python3 <G>/math_check.py`.
- `math_check_controls.py`: `python3 <G>/math_check_controls.py`. It loads
  `math_check.py` from its own folder.
