---
name: theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/refutation_review/grade
title: 'Grade: L134 refutation-charge whole-claim review'
desc: |
  Grade of the L134 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session (Claude
  Fable 5.1): contract and independence checks with the content test,
  extraction fidelity against the frozen revision, the grader's own check of
  the two load-bearing steps, reruns of the author evidence, the reviewer's
  code and the five planted controls; grade PASS, verdict refutation-failed
  warranted, tier 1 asserted with four filing conditions.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# Grade: L134 refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment.
- **Report graded:** `report.md`, filed in the folder
  `collatz/theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/refutation_review/`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**), with its independent code (under an adjacent
  `work/` folder at grading time; filed flat in that folder): `indep.py`,
  `indep_output.txt`, `tight.py`, five `plant*.py`.
- **Subject:** L134 (span depth-capacity ledger) frozen on
  **2026-09-18T14:25:53Z**, read in the read-only review worktree, which held
  the repository as it stood on that date (tree clean). Paths:
  `collatz/theory/wall/drift/L134_depth_capacity_ledger/_index.md`
  (`statement:` field with its Conventions and Scope paragraphs), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`; premise statement fields of L63
  (`collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`) and L29
  (`collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`), and
  the L63 standing row.
- **Review kind:** refutation-charge whole-claim review (not a Lean fidelity
  audit; L134 has no Lean declaration).

## Grade

**PASS.**

## Tier asserted

**Tier 1.** Under `wiki/verification.md` (Grading and claim standing) and
`wiki/anatomy.md` (Tiers), a PASS grade on a refutation-charge whole-claim
review whose verdict is refutation-failed is the tier-1 acceptance. This grade
is that acceptance. The card records tier 1 citing this grade and asserts no
tier of its own. Tier 2 is not asserted: there is no kernel proof of L134.

## 1. Contract check

Every required part is present and identifiable in the report:

- Subject block: reviewer role and model; frozen revision (short and full
  hash) and the checkout it resolved in; repository-relative paths as the
  extraction files name them; exact claim scope and convention; read set and
  explicit not-read set; location of the independent reasoning and code with
  rerun lines; the author-evidence rerun line and its outcome.
- Independence section, and a closing Independence facts section.
- Attacks: eleven numbered attacks, each with outcome.
- Findings: seven numbered findings, each classified.
- (a) Restatement preserving quantifiers, the germ hypothesis
  `q n_{t2} != r`, the distinctness hypothesis, the composition
  `e_S = 2 a_S`, the convention (charter map C, span-local quantities, depth
  defined directly, natural log via the named chain).
- (b) Checklist verdicts item by item: all seven canonical modes, all twelve
  named patterns, the Collatz-specific 2-adic conjugacy item, and the two
  neighbouring disciplines; inapplicable items marked explicitly.
- (c) Three weakest steps re-derived. (d) Strongest attack with the
  structural reason it fails. (e) Dependencies with the standing reading used
  and the frozen/live distinction disclosed.
- Verdict spelled in full: refutation-failed. Limitations section present.

Assignment defects the reviewer disclosed, resolved here:

- `standing_rows.md` carried only L63's row. L134's own row is outside the
  reviewer's subject (the card's tier is excluded from the review). L29 is
  cited in (iii) and the proof as terrain only; the proof states and proves
  the one direction it uses (a repeated value `n_{j1} = n_{j2}`, `j1 < j2`,
  forces periodicity from `j1` by determinism of C), which I confirm is
  complete on its own, so L29 is not an (e) citation. Independently, L29
  stands proved, tier 1, no stale mark as of 2026-09-18T14:25:53Z and in
  the live ledger, so (e) would be met even if it were consumed. Resolved;
  no repair needed.

## 2. Independence check

- The read set disclosed is the frozen extraction (statement field with
  Conventions and Scope, proof, evidence excluding `evidence/verify/`, premise
  statement fields, the L63 standing row), the two law pages, and the
  `tools/` package files the evidence imports. No card, research page,
  `evidence/verify/` folder, review, grade or ledger was opened; no tree
  search; nothing delegated; no subagent; no messages received.
- I confirmed the extraction is byte-faithful: `_proof.md`, `evidence/_index.md`
  and `evidence/main.py` are identical to the frozen files (`diff` empty);
  `statement.md` reproduces the card's `statement:` field, Conventions and
  Scope paragraphs; the premise files reproduce the L63 and L29 statement
  fields in the frozen ledger.
- Disclosed exposure: the assignment text summarized the claim and named
  attack surfaces. Materiality ruling by the content test: **immaterial**.
  Nothing in the report could only have come from excluded material. The
  card's Standing paragraph (excluded) describes an earlier, unretained review
  by distinctive details (instance counts, a 128-bit start, a de-logged check
  to k = 1500, an RHS-1 strengthening); none of these appear in the report,
  and the report's attacks that produced findings (the Scope-paragraph witness
  `[109,113)`, the log-base analysis, the first-repeat-index definition, the
  `typer` import) are the reviewer's own. The direction of attack and the
  strength of the refutation charge are those of the contract, not of any
  author narrative.
- The frozen subject stayed unchanged: the checkout held the repository as
  it stood on 2026-09-18T14:25:53Z, and the L134 and L63 folders are
  identical in the trees as they stood on that date and on
  2026-09-18T19:46:23Z.

## 3. Mathematical core, checked by the grader

I did not take the verdict on trust. Own script: `grader_check.py`, filed in
the folder named above (standard library, exact arithmetic except the final
log scans; exit 0, all 19 checks pass).

**Load-bearing step 1, (i) then (ii).** Per step, odd `n -> 3n + 1 =
3n (1 + 1/(3n))` and even `n -> n/2`; the product over `[t1, t2)` telescopes
to `n_{t2} = n_{t1} 3^{a_S} 2^{-e_S} P_S`, hence (i). For (ii),
`q n_{t2} - r` is a nonzero integer, `2^{d2}` divides it, so
`2^{d2} <= |q n_{t2} - r| <= q n_{t2} + |r|` (triangle inequality; no sign
condition on r; oddness of q unused); multiplying by `2^{e_S}` and
substituting (i) gives the display. Checked exactly on 7500 random spans of
300 random orbits and 22218 span x germ instances including `r = 0`, `r < 0`,
`|r|` up to `10^12`, and `r` adjacent to `-q n_{t2}`.

**Load-bearing step 2, (iii).** Sorted pairwise-distinct odd positives satisfy
`m_i >= 2i - 1`; `m -> 1 + 1/(3m)` is decreasing, so `P_S <= C(k_S)`; each
factor is `<= 1 + 1/(3 V_S)`, which needs no distinctness. Log chain:
`ln C(k) <= S_k/3` (termwise `ln(1 + x) <= x`), `S_a <= 1 + H_{a-1}/2`
(exact Fractions to a = 500), `H_m <= 1 + ln m`, so
`ln C(a) <= 1/2 + (1/6) ln(a - 1) <= 1/2 + (1/6) ln a` for `a >= 2`, and
`ln(4/3) <= 1/2` at `a = 1`. The display holds numerically to k = 300000
(minimum slack 0.2123). The constant 1/2 is proved for the natural
logarithm, which the Conventions paragraph fixes by naming the chain.

**Evidence and witnesses.** Author evidence rerun from the frozen tree with
the commissioned line: `--quick` exit 0, `ALL CHECKS PASS (12 checks)`; full
exit 0, `ALL CHECKS PASS (13 checks)` (CPython 3.13.12). The reviewer's
`indep.py` reruns green (22 legs); each of the five planted controls exits 1,
and each plant is a one-line edit of `main.py` as described (verified by
`diff`). Confirmed: the 27-orbit's first repeated value is `n_112 = n_109 =
4`; the span `[109,113)` is `4, 2, 1, 4` with odd values `[1]` and
`P_S = C(1) = 4/3` (finding 1's witness); the control `[100,250)` repeats odd
values and violates the cap; the ride of 3 attains `P_S = C(3) = 128/81`; the
base balance is exactly 1; every (iv) certificate and rate inequality holds;
the 5x+1 mirror identity holds on 2000 random spans with `P5_S > 1` iff
`a_S >= 1`.

**Dependency standing (e).** L63 is the one consumed premise (its (ii) chain,
restated in full in the proof). Frozen reading of 2026-09-18T14:25:53Z:
proved, tier 1, no stale mark. Live reading at grading time (the main
checkout as it stood on 2026-09-18T19:46:23Z): proved, tier 1,
`depends_on: []`, no `standing: stale`; the L63 card is unchanged between the
two revisions. (e) is satisfied on both readings.

**Findings.** I concur with the reviewer's classification: findings 1-3 and 7
are wording or presentation items, 4-6 are disclosures; none is a false
clause of (i)-(v), none is an unproved load-bearing step, none is a canonical
failure mode. Finding 1 (the Scope sentence "a cycle-containing span has
repeated odd values") is literally over-general, as its witness shows, but
the clause it explains, (iii)'s distinctness hypothesis, is stated and proved
correctly; the sentence is explanatory prose, not a clause, and the verdict
does not turn on it. Grader observation on finding 7: `S_k/3 - (ln k)/6`
equals 1/3 at k = 1 and decreases (checked to k = 300000, converging to about
0.327), so `ln C(k) < 1/3 + (1/6) ln k`, and the log2 reading
`log2 C(k) < 0.481 + (1/6) log2 k` also holds on that range; the statement
is therefore not endangered by the base, but only the natural-log reading is
what the written chain proves, so the reviewer's suggestion to write
"natural log" once stands.

## 4. Verdict on the report

The report meets the whole contract, its independence is established by its
own disclosures and by the content test, and its verdict **refutation-failed**
is warranted by what I re-derived and reran. **PASS.**

## Conditions

1. **Dependency standing at filing.** L63 must stand proved at tier >= 1 with
   no `standing: stale` mark in the live ledger when the record is filed.
   Confirmed in the live checkout as it stood on 2026-09-18T19:46:23Z; the
   integrator re-reads the row at filing and does not silently use the frozen
   reading if it has changed.
2. **Durable record.** File under
   `collatz/theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/`
   the report, the reviewer's independent code and transcript (`indep.py`,
   `indep_output.txt`, `tight.py`, the five `plant*.py`), this grade, and the
   grader's `grader_check.py`, identified by date (2026-09-18T14:25:53Z) and
   the paths above. Replace the machine-local scratch paths in the filed
   copies with repository-relative paths (mechanical path maintenance; no
   check or subject changes). Keep role-and-model attribution only; no seat,
   session or harness names.
3. **Card standing.** The card records tier 1 citing this grade and asserts no
   tier of its own; it names the reviewer and the grader by role and model;
   its Standing text quotes this report's verdict-bearing content accurately
   (verdict refutation-failed; seven findings, none load-bearing; grade PASS)
   and states that the current statement, Conventions and Scope text are the
   reviewed text; the Roadmap's tier-1 item is reconciled in the same change.
4. **If the wording repairs are made** (finding 1: "a span that covers an odd
   cycle value twice has repeated odd values"; finding 7: "natural log" in
   (iii); finding 2: cite the one-line floor argument rather than (iii)'s
   conditional clause in (iv)(c)), they change no clause of (i)-(v) and no
   check. Make them in a change whose standing line discloses that the Scope
   or statement wording postdates the reviewed text, or leave the reviewed
   text as is; do not edit the filed report to imply it reviewed the repair.

## Recommendations (non-blocking)

- Evidence docstring: "t <= 111 on the 27-orbit, before cycle entry" is
  imprecise (cycle entry is index 109; the first repeated value is index
  112); the leg is conservative and its explicit distinctness check is what
  matters (reviewer finding 3).
- Keep the equality-case leg (ride of 3): it is the leg that pins the exact
  form of `C(k)` (reviewer finding 4; plant 4 is caught only there).
- The `from tools import Checker, evidence_parser` line requires `typer`
  through `tools/__init__.py`; the docstring's "only the standard library and
  the repository package tools" is literally true but a bare interpreter
  without `typer` fails before any check runs (reviewer finding 6).
