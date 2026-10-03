---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_2/grade
title: 'L68 grade: refutation-charge whole-claim review as of 2026-09-19T01:16:09Z'
desc: |
  Grade of the L68 refutation-charge review of 2026-09-19 by a separately
  spawned fresh-context session: contract and independence checks with the
  content test on one disclosed exposure, ruled immaterial; the extraction
  byte-compared with the frozen revision; reruns of the author evidence and
  the reviewer's leg; the grader's own pure-Python recount and hand
  re-derivations of the load-bearing steps; grade PASS, verdict
  refutation-failed accepted, tier 1 asserted with six filing conditions.
tags: []
sources: []
created: 2026-09-19T03:00:00Z
updated: 2026-09-19T03:00:00Z
---

# L68 grade: refutation-charge whole-claim review as of 2026-09-19T01:16:09Z

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- Report graded: `report.md` in this record folder,
  `collatz/theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_2/report.md`
  (read at grading time as the reviewer's scratch copy, filed here with
  path maintenance; reviewer: fresh-context session, Claude Fable 5.1;
  verdict **refutation-failed**).
- Subject: the tree as it stood on 2026-09-19T01:16:09Z, paths under
  `collatz/theory/models_computation/L68_congruence_covering_partition/`:
  `_index.md` (`statement:` field and the `**Conventions.**` paragraph),
  `_proof.md`, `evidence/_index.md` (standard cut), `evidence/main.py`,
  `evidence/util/ndk.py`, `evidence/util/dfa.py`; premises L20 and L21
  (`statement:` fields of their `_index.md` and their rows in
  `collatz/standing.md`).

**Grade: PASS.** **Verdict accepted: refutation-failed.** **Tier asserted: 1.**
Under `wiki/verification.md` ("Independence and the assignment"; "Grading and
claim standing") a PASS grade on a refutation-charge whole-claim review whose
verdict is refutation-failed is the tier-1 acceptance; the card records tier 1
citing this grade and asserts none of its own. Conditions at filing are listed
at the end.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and independence facts; frozen commit (short
  and full hash) and repository-relative paths; exact claim scope and
  convention; independent code location with rerun instructions.
- Author-evidence rerun (quick and full, exit codes, check counts, runtime).
- (a) Restatement in the reviewer's words, quantifiers and horizons kept.
- Attacks 1-13 with route and outcome.
- (b) Checklist verdicts: all seven canonical modes, all twelve named
  patterns, the Collatz-specific 2-adic item, and both neighbouring
  disciplines, each with an explicit verdict or "not applicable".
- (c) Three weakest steps re-derived. (d) Strongest attack with why it failed.
- (e) Dependencies with the reading used (frozen rows, confirmed by
  `git show`). Numbered findings 1-7. Dependency standing section. Verdict,
  spelled in full. Limitations. Independence section with an exposure
  disclosure.

Consumed rows, derived from the frozen bytes by me: the statement cites L21
once ("parity words biject with classes (L21)"); the Conventions paragraph
names L67 as a contrast ("unlike the canonical integer encodings of L67");
the proof cites L21 (section 4, "the L21 bijection"; section 5, "the survivor
tables being the data of L21"); `depends_on` is `[L20, L21]`; the evidence
cites no claim. The assignment supplied L20 and L21. L67 was not supplied; I
resolve that omission as no defect: nothing is derived from L67, it is
terminology only, not an (e) citation.

One inexactness in the report's own reproducibility note: it says its leg ran
"82 checks"; the transcript and my rerun show 88 check lines, and 82.2 s was
the wall time. Correct at filing (condition 6). It does not bear on the
verdict.

## 2. Independence check

- The extraction the reviewer read is the frozen subject: I compared it with
  the frozen paths as they stood on 2026-09-19T01:16:09Z. `_proof.md`,
  `evidence/main.py`, `evidence/util/ndk.py`, `evidence/util/dfa.py` are
  byte-identical; the `statement:` fields of L68, L20 and L21 appear
  verbatim inside `statement.md` and `premises/*.md`; `standing_rows.md`
  equals the frozen L20 and L21 rows; `evidence/_index.md` differs only by
  the removed `verify/` link paragraph, which is exactly the cut the law
  prescribes.
- Read set beyond the extraction: `wiki/verification.md`, `wiki/anatomy.md`
  "Tiers", and `tools/__init__.py`, `tools/core/harness.py`,
  `tools/core/maps.py` (lines 1-140). The evidence imports `Checker`,
  `evidence_parser` and `t_step` from `tools`, so those files are required
  inputs; `grep -rn 'L68\|congruence_covering' tools/` returns nothing.
- Nothing delegated, no messages received, no tree search, no card body,
  research page, `evidence/verify/` folder, review or grade read (report's
  own disclosure; nothing in the report's content contradicts it).
- Disclosed exposure. After the attacks and before writing the report, while
  confirming frozen bytes, three items outside the extraction reached the
  reviewer: (i) the cut `verify/` paragraph of `evidence/_index.md`, which
  names an earlier harness "that confers no tier" and a graded review of
  2026-09-18 "with nine mutation probes and the grader's recount"; (ii) the
  subject line of the repair commit of 2026-09-19T01:16:09Z, "Repair L68's
  (3, -1) piece-inventory clause as the review's grade sketched"; (iii) L68's
  own `standing.md` row (proved, tier 0). I confirmed each item is what the
  reviewer says it is. **Materiality ruling: immaterial**, by the content
  test. None of the three items carries mathematical content (no witness,
  count, formula or finding). Nothing in the report could only have come from
  them: the report's findings are a negative-member counterexample to proof
  section 4 bullet 3, an attribution defect on the bijection, and
  evidence-design notes, none of which the exposed text mentions; the 5 mod 8
  counterexample the report discusses is in the frozen proof itself. The
  attack directions did not follow the exposure: every exact count and
  extremum in the statement was recounted by two routes, as the checklist's
  "extremal claims in the claim's own units" requires of any statement with
  "exactly", and the piece clause was attacked member-side and class-side
  like the b = +1 clauses. The refutation charge was applied in full (a false
  proof sentence found, ten planted controls run). The reviewer's saved
  transcripts (`verify_run.txt` 19:55, `planted_controls_run.txt` 19:56,
  `report.md` 20:04, extraction 19:28-19:34) are consistent with the stated
  order. No fresh reviewer is required. The exposure and this ruling must be
  stated on the record's index page and in the card's Standing paragraph
  (condition 3).
- Author, reviewer and grader are three distinct sessions; the report
  identifies the reviewer by role and model only; this grade does the same for
  me. I am not blind (I read the card's Standing text to check the verifier
  quotations, as the law assigns to the grader).

## 3. Mathematical check

I did not take the verdict on trust.

**Author evidence rerun** (a copy of the frozen `evidence/` bytes from
`git archive` of the tree as it stood on 2026-09-19T01:16:09Z,
`PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH` at the read-only worktree):
`main.py --quick` exit 0, `ALL CHECKS PASS (42 checks)`, 0.18 s CPU;
`main.py` (full) exit 0, `ALL CHECKS PASS (43 checks)`, 0.61 s
CPU. Matches the report and the evidence page's "~0.1 s / ~0.6 s".

**Reviewer's leg rerun** (`verify_L68.py`, filed beside this grade): exit 0, 88 `[ok]` lines, no
`[FAIL]`, 63.6 s; the check lines are identical to the filed `verify_run.txt`.

**Grader's own recount** (`grader_recount.py`, filed beside this grade, transcript
`grader_recount_run.txt`, exit 0, 14 s): pure-Python integers, direct orbit
simulation from the statement's definitions, no affine bookkeeping, no rho
recurrence, no author or reviewer code imported. Route: the never-dipped set is
grown level by level, but every child class is classified by simulating its
own representative from scratch (asserting it never dips before its level,
which tests the parity-agreement claim on every class); whole-modulus brute
force at k = 10, 14, 18 for (3, +1) and k = 8, 12 for the other rigs confirms
the grown sets as sets; minimal automaton sizes by explicit residual
(suffix-set) counting plus one dead sink; N3(40) by a forward parity-word DP.
Confirmed: (P1)/(P2)/(P3) at every k to 22 / 12 / 12; N3(1..22) equal to the
statement's table, N3(19..22) = 14,990 / 27,328 / 46,611 / 93,222,
N3(40) = 6,402,835,000 with the k = 40 identity; the 22-term minimal-size
sequence for (3, +1) and its 12-term prefix for (3, -1); parity words of the
2^12 classes pairwise distinct on all three rigs; (Q1) rho_j >= 0 for every
class, j <= 18 (m = 3) and j <= 12 (m = 5); (Q2) per first-dip class at its
first-dip level, lo <= 1 with max exactly 1, attainers exactly (1, 0), (2, 1)
for m = 3 and (1, 0), (5, 1), (7, 13), (7, 17) for m = 5, each a T^j fixed
point, no class with T^j(c) > c strictly, sweep count = sum g(j); (3, -1):
1,767 pairs with d < 0 and rho_j < 0, 1,755 with U >= 1, 12 with U = 0, exactly
48 piece entries with per-level split 3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5,
11:18, 12:8, first witness (3, 2 mod 8, U = 9) unique at level 3; every member
in [1, U] of every entry dips at its level, the first member above U does not,
negative members dip, at every non-entry pair the least positive member does
not dip; the member-side sweep of n < 2^16 (no class data) yields exactly the
48 pairs (18 members, largest 92), all ray-covered at some drift-dip level
<= 12; none of the 48 lies in a class never-dipped through its level; DC2
diff counts 2 / 4 / 2048 at k = 2 / 3 / 12, residue 1 (level 2 vs never
through 12), ND_2 = {'11'} vs {'10'}; DC1 numerics identical between the signs
to k = 12.

**Hand re-derivations of the load-bearing steps.**

1. Affine identity and bijection (proof section 1; report attack 1, Finding
   2). For n' = n + t 2^j, by induction on i < j the offset after i steps is
   t 2^{j-i} m^{a_i}, even, so parities agree and the halving/odd step keep
   the form; at i = j the offset is t m^{a_j}. With t odd the offset is odd,
   so c and c + 2^j have opposite (j+1)-th parities: class -> parity word is
   injective at every level, and 2^j classes onto 2^j words is a bijection.
   The proof states the even-t half ("even exactly when t is even") and leaves
   the odd-t half implicit while attributing the bijection to L21. I read
   L21's frozen statement: it is scoped to (3, +1) and uses "its parity word"
   definitionally, with no bijection clause. The reviewer's Finding 2 is
   correct, and correctly judged not load-bearing: the frozen subject supplies
   the argument, for all odd (m, b).
2. Piece bound and inventory completeness (proof section 4 bullet 2; report
   (c)3). For d < 0, rho_j < 0, n >= 1: n d > rho_j iff n|d| < |rho_j| iff
   n < |rho_j|/|d| iff n <= ceil(rho_j/d) - 1 = U. The class of 0 has a_j = 0
   and d = 2^j - 1 > 0, so every qualifying class has least positive member
   c in [1, 2^j), and a member lies in [1, U] iff c <= U. Piece entries have
   c < 2^12, so a member sweep to 2^16 is complete. Hand instance: 2 -> 1 ->
   1 -> 1 under (3, -1), a_3 = 2, rho_3 = 8 - 18 = -10, d = -1, U = 9.
3. lo identity (proof section 4 bullet 1; report (c)2). lo >= 1 iff
   floor(rho/d) >= c iff rho >= c d iff 2^j(c - T^j(c)) <= 0 iff T^j(c) >= c;
   lo <= 1 iff (c + 2^j) d > rho iff the member c + 2^j dips. So "max exactly 1
   attained exactly by fixed-point classes" is equivalent, at the horizons,
   to: c + 2^j dips at every first-dip class and T^j(c) > c never occurs.
   Both hold in my recount.
4. Finding 1 witness by hand: (3, +1), class 3 mod 4, T(3) = 5, T(5) = 8, so
   a_2 = 2, rho_2 = 4·8 - 9·3 = 5 >= 0, d = 4 - 9 = -5; n = -5 = 3 mod 4 has
   T(-5) = -7, T(-7) = -10 < -5, and n d = 25 > 5. The proof's bullet "If
   d < 0 and rho_j >= 0, no member dips at level j" is false on Z. No
   statement clause consumes it: the b = +1 ray sentence concerns d > 0, and
   the piece definition requires rho_j < 0. Repair: "no positive member".

**Findings assessed.** Findings 1 and 2 are real, correctly classified as
proof-text and attribution defects that no statement clause consumes; the
proof retains a complete argument for every clause, so this is not "proof
defective; statement unresolved". Finding 3 (the P2 identity legs hold by
construction for any exhaustive classification) is correct; (P2) as a
sentence is true and its content rides on the g/N cross-checks. Findings 4-7
are informational and accurate. Two grader observations of the same class as
Finding 2, mathematically inert: proof section 5's "the survivor tables being
the data of L21" covers the m = 5 table, which L21 (scoped to m = 3) does not
supply; and the statement's parenthetical "CONFIRMATION of recorded values,
not first computation" for N3(19), N3(21), N3(22) points at no card that pins
N3(21) or N3(22) (L21's evidence DP produces N3(k) for every k <= 40 on each
run but pins only N3(20) and N3(40)); it is a novelty disclaimer, not a
mathematical clause, and the values are true by three routes.

**Dependencies.** L20 and L21: `proved`, tier 1, no stale mark as of
2026-09-19T01:16:09Z (frozen rows) and in the live ledger of the main
checkout of the repository as it stood on 2026-09-19T01:21:48Z at the
time of grading. L20 is declared but not consumed; L21 is consumed for the
anchors N3(20), N3(40) (recomputed) and cited, inexactly, for the bijection
(proved inside the subject). No tier-0 load-bearing citation. The subject
paths are unchanged between 2026-09-19T01:16:09Z and 2026-09-19T01:21:48Z
(`git diff --stat` empty).

**Verifier quotations.** The card's Standing text as of 2026-09-19T01:16:09Z
describes the earlier `refutation_review/` record, not this review; the
integrator writes this review's characterisation at filing (condition 4).

## 4. Grade, tier and conditions

**PASS.** The report meets the whole contract, the reviewer's independence is
established with one disclosed exposure ruled immaterial above, and the
verdict **refutation-failed** is warranted by my own reruns, recount and hand
derivations. **Tier 1 is accepted by this PASS.** No Lean condition applies
(no Lean declaration; this is not a fidelity audit).

Conditions at filing:

1. Retain under `evidence/verify/` (a folder named by the subject revision):
   the report, this grade, the reviewer's `verify_L68.py` and
   `planted_controls.py` with their transcripts (`verify_run.txt`,
   `planted_controls_run.txt`, `full_run.txt`), and the grader's
   `grader_recount.py` with `grader_recount_run.txt`. Scratch-only code
   cannot satisfy the recomputation requirement. Replace the machine-local
   scratch paths in the code (`EXTRACTION`, `SRC`, `PYPATH`) and in the
   report's Subject and Independence sections with repository-relative paths
   (mechanical path maintenance only; convention 8), then rerun both legs
   from the filed bytes.
2. Re-read L20 and L21 in the live ledger at filing: tier >= 1, no stale
   mark. This acceptance is conditional on that reading.
3. State the disclosed exposure and the materiality ruling (immaterial, by
   the content test, section 2 above) on the record's index page and in the
   card's Standing paragraph.
4. The card records tier 1 citing this grade and asserts none of its own;
   names reviewer and grader by role and model only; writes
   refutation-failed in full; and characterises the review exactly as the
   report reads, including that Findings 1 and 2 stand as reviewed.
5. The `statement:` field and the Conventions paragraph must remain the
   reviewed bytes. If the proof-text repairs are applied (Finding 1: "no
   positive member dips at level j"; Finding 2: state the odd-t injectivity
   sentence in section 1 and cite it instead of L21; section 5: attribute
   only the m = 3 table to L21), the card's standing line must say the
   current proof text differs from the reviewed text at those places.
6. Correct the report's self-description "82 checks" to the 88 check lines
   its leg runs (82.2 s was the runtime), in place or on the index page.
