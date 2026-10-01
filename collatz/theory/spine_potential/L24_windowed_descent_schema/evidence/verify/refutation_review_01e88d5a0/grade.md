---
name: theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/grade
title: "L24 grade: refutation-charge whole-claim review"
desc: |
  Grade of the L24 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks with the immateriality ruling on the pyproject.toml grep, hand
  re-derivation of both load-bearing steps, reruns of the author
  evidence, the independent leg and the planted controls, spot-checks of
  the reviewer's coverage and harness arguments; grade PASS; tier 1
  asserted, tier 2 declined for want of a fidelity audit of
  Collatz.L24.claim.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L24 grade: refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author of L24 and from the reviewer; given only this assignment.

- **Subject:** L24 (windowed descent schema) frozen at revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), read from a read-only
  worktree of that revision (HEAD confirmed, clean tree before and after this
  grading). Repository-relative paths:
  `collatz/theory/spine_potential/L24_windowed_descent_schema/_index.md`
  (statement field), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`, and the L24 row of `collatz/standing.md`.
- **Report graded:**
  `collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Reviewer code checked:** `independent_search.py` beside this grade and
  the six `plant_P*.py` mutation copies, filed under `planted/` as diffs
  against the frozen `evidence/main.py`.
- **Grade: PASS.**
- **Tier asserted: 1.** Under `wiki/verification.md` (Independence and the
  assignment), a PASS grade on a refutation-charge whole-claim review whose
  verdict is refutation-failed is the tier-1 acceptance; this grade is that
  acceptance. **Tier 2 declined:** the review did not audit the fidelity of
  the Lean declaration `Collatz.L24.claim` to the statement of record (the
  reviewer did not read any Lean file, by design of the assignment); the
  kernel proof therefore still lacks its independent whole-statement fidelity
  audit and does not raise the tier.

## 1. Contract check (every part present)

Checked against `wiki/verification.md` "Report contract — void if any part is
missing". Nothing is missing.

| Part | Present | Notes |
| --- | --- | --- |
| Subject block: reviewer role and independence facts | yes | role and model only; fresh context, no authorship, no messages, no delegation |
| Subject block: frozen commit and repository-relative paths | yes | `01e88d5a0` full hash; the five paths above; extraction folder identified |
| Subject block: exact claim scope and convention | yes | whole statement field; `[map: abstract]`; no Conventions/Scope paragraph exists on the card (confirmed) |
| Subject block: independent reasoning, code location, rerun instructions | yes | proof re-derivation plus `independent_search.py` (`python3 independent_search.py`, exit 0) and six planted controls |
| Author evidence rerun (reproducibility notes are claims) | yes | verbatim rerun in both modes, counts and ranges recorded |
| Attacks | yes | twelve numbered attacks, each with an outcome |
| (a) Restatement | yes | preserves S, F, t, (W, <) well-founded strict partial order, Phi and m on S \ {t}, "(a) or (b) at every n != t", conclusion with k >= 0, convention |
| (b) Checklist verdicts, item by item | yes | all seven canonical modes, all twelve named patterns, the Collatz-specific 2-adic item, and both neighboring disciplines are given explicit verdicts; inapplicable items marked as such |
| (c) Weakest steps (up to three) | yes | three steps re-derived in the reviewer's words, plus an independent direct proof by well-founded induction |
| (d) Strongest attack | yes | the endpoint-sequence descent argument (mathematics) and P3b (evidence), each with why it failed or what it showed |
| (e) Dependencies and dependency standing | yes | `depends_on: []`, derived from the frozen bytes by grep; no consumed rows; reading recorded (frozen rows at 01e88d5a0; no premise means no live-ledger change can alter it) |
| Numbered findings with severity and load-bearing status | yes | four findings, none load-bearing |
| Verdict spelled in full | yes | **refutation-failed** |
| Limitations | yes | six items |
| Independence section: separation, allowed and actually read, subject unchanged, exposure | yes | see section 2 |

The reviewer's independent code is scratch-only. This does not void the
report: the reviewer states, and I agree, that the warrant for L24 is the
mathematical re-derivation of the proof (an abstract theorem), so the
"purely mathematical verification need not manufacture executable evidence"
clause applies; the computational legs are supplementary. Retention is a
filing condition (section 5), not a contract defect.

## 2. Independence check

- **Read set.** The report discloses reading: the frozen extraction folder
  (`statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `standing_rows.md`), `wiki/verification.md` whole, the `## Tiers` section of
  `wiki/anatomy.md`, and in `tools/`: `__init__.py`, `core/__init__.py`,
  `cli/__init__.py`, `core/harness.py`, `core/maps.py` lines 1-60 and 84-100,
  `core/orbits.py` lines 80-140, and a grep of third-party import lines in
  `tools/cli/*.py`. Operational reads: `git rev-parse HEAD`,
  `git status --short`, and a grep of `pyproject.toml` for two dependency
  names.
- **Extraction fidelity.** I diffed the extraction against the worktree at
  `01e88d5a0`: `_proof.md`, `evidence/_index.md` and `evidence/main.py` are
  byte-identical; `statement.md` reproduces the card's `statement:` field
  exactly; `standing_rows.md` matches the L24 row of `collatz/standing.md`.
  The worktree matches HEAD (`git diff --stat HEAD` empty on the card folder).
  No `evidence/verify/` folder exists on the card, so nothing of that kind
  could have leaked through the extraction.
- **`tools/` reads.** The `tools/` package is shared infrastructure that
  `main.py` imports (`Checker`, `collatz_c`, `evidence_parser`,
  `hitting_time`); reading the four imported helpers is necessary to rerun
  and audit the evidence. I grepped `tools/` for `L24`: the only hit is an
  unrelated path string (`L240...`) in `tools/core/display_extinction.py`,
  which the reviewer did not read. No claim content was exposed.
- **`pyproject.toml` grep — materiality ruling: immaterial.** Content test:
  the grep exposed the dependency names `plasma-wiki` and `typer`, which are
  also visible from the `tools/cli/*.py` import lines the reviewer was allowed
  to read and from the import error any interpreter without them raises.
  Nothing in the report could only have come from `pyproject.toml`; no attack
  direction and no part of the refutation charge followed from it. Finding 4
  (packaging observation) is derived from the import chain, not from the
  grep. Ruling recorded here as the contract requires.
- **Content test against excluded material.** I read the card body
  (Significance, Honesty, Generality, How to verify, Standing, Roadmap) as the
  non-blind grader. Nothing in the report depends on it: the report does not
  mention L25, the Significance paragraph, the prior unrecorded review the
  Standing paragraph describes, or the Lean file layout the Standing paragraph
  names. Every fact the report uses about well-foundedness, the converse, and
  the Lean declaration name is present in `_proof.md` Remarks 1-3 or in the
  standing row. The inferred card path follows from the `_proof.md`
  front-matter `name` and the standing-row link.
- **Delegation and receipt.** The report states no messages received or sent,
  no subagents, no delegation, no tree search. Nothing in the report's
  content contradicts this. Judged from disclosures, as the assignment
  directs.
- **Writes.** Nothing was written under the worktree or the main checkout;
  I confirmed the worktree is clean after the reviewer's and my own runs.

## 3. Mathematical check (not taken on trust)

### 3.1 Re-derivation of the two load-bearing steps

Let S_bad = { n in S : F^k(n) != t for all k >= 0 } and suppose S_bad is
nonempty.

**Step A (minimal element exists and Phi is defined there).** F^0(t) = t, so
t is not in S_bad; hence S_bad is a subset of S \ {t}, the domain of Phi, and
Phi(S_bad) is a nonempty subset of W. A well-founded strict partial order has,
in every nonempty subset, an element w with no element of that subset
strictly below it (minimal, not least; totality and transitivity are not
invoked). Choose such a w in Phi(S_bad) and an n in S_bad with Phi(n) = w.
Since n != t, the hypothesis applies at n. Holds.

**Step B (the window endpoint stays bad and descends).** Alternative (a)
would give some k in {1, ..., m(n)} with F^k(n) = t, contradicting n in
S_bad; so (b) holds: n' := F^{m(n)}(n) != t and Phi(n') < Phi(n) = w. If
F^j(n') = t for some j >= 0 then F^{m(n)+j}(n) = F^j(F^{m(n)}(n)) = t,
contradicting n in S_bad; so n' in S_bad and Phi(n') is an element of
Phi(S_bad) strictly below w, contradicting the minimality of w. Hence S_bad is
empty. For n = t the conclusion holds with k = 0. Holds.

Only iterate composition F^{a+b} = F^b o F^a and the definition of a minimal
element are used. No bound on m, no finiteness or injectivity of F, no
F(t) = t, no totality or transitivity of <. The reviewer's attacks 1-6 and
weakest steps (c) 1-3 say the same and are correct. The reviewer's
restatement (a) matches the statement field hypothesis by hypothesis
(quantifier over every n in S \ {t}; (a) as t among F(n), ..., F^{m(n)}(n);
(b) as F^{m(n)}(n) != t and strict Phi-descent at the endpoint) and in its
conclusion (every n in S, k >= 0, convention `[map: abstract]`).

### 3.2 Evidence reruns (from grading-time copies, frozen `tools/` on the path)

Interpreter: the repository `.venv` Python 3.12.13, `PYTHONPATH` set to the
worktree so that `tools` resolved to the review worktree's
`tools/__init__.py` (printed and confirmed); `PYTHONDONTWRITEBYTECODE=1` so
no bytecode was written into the worktree.

- Author `main.py --quick`: 7 checks, `ALL CHECKS PASS (7 checks)`, exit 0,
  0.12 s. Author `main.py` (full): 11 checks, `ALL CHECKS PASS (11 checks)`,
  exit 0, 2.8 s. Transcript lines (posets=19, relations=25, N=2..5, M ranges,
  mutations A/B, converse witness on {1..1000}) match the docstring and the
  report.
- Reviewer `independent_search.py`: `INDEPENDENT LEG: ALL PASS`, exit 0,
  5.9 s; counts 19 / 25 / 219 confirmed (the known numbers of labeled posets
  on 3 and 4 points and of labeled DAGs on 3 nodes); 0 bad in every L24 leg;
  sanity mutations 2610 (non-strict, N=3) and 48 (cyclic W, N=4) as reported.
  I read the leg: reverse-BFS reachability, existential m per state (an
  equivalent reformulation, since the conclusion does not depend on m),
  Kahn-peeling acyclicity, transitive-closure poset generation, and target
  enumerated over all of S. It is structurally distinct from the author's
  forward-iteration, m-tuple-enumeration route, as the report says.
- Planted controls (each verified by `diff` to be the one- or two-line
  mutation the report describes): P3b (ascent at both sites) passes all 11
  checks with exit 0, exactly as Finding 1 states; P5 (descent requirement
  removed) fails four legs with 342 / 27702 / 36450 / 27702, exit 1; P1
  (vacuous conclusion) fails both mutation legs, exit 1. All match the
  report's numbers.

### 3.3 Reviewer's derivations spot-checked

- **Coverage argument (attack 9).** For |S| <= 4 with t fixed, the three
  non-target states carry at most three Phi-values, whose induced order is a
  strict partial order on <= 3 points and so a restriction of one of the 19
  labeled posets on {0,1,2}; the search enumerates all of them with all Phi.
  For an orbit that never hits t, every value at a position >= 1 first appears
  at a position in {1,2,3} (at most three distinct values), and (b) at m
  depends only on the value F^m(n); for an orbit that hits t first at position
  k, the states n, F(n), ..., F^{k-1}(n) are k distinct non-target states, so
  k <= 3. Hence M <= 3 covers every m. The author's N <= 4, w = 3, M <= 3
  search is complete up to relabeling. Correct.
- **Harness soundness (attack 8).** `conclusion_holds` checks F^0..F^{N-1};
  if none is t, F^N(n) cannot be t either (N+1 distinct states impossible), so
  the `else` branch's `return False` is right. `hypothesis_holds` tests the hit
  before indexing Phi, and evaluates the endpoint only when x != 0. Correct.
- **Finding 1 (P3b).** On a finite W the reverse of a strict partial order is
  again a well-founded strict partial order, so L24 applied to (W, >) makes the
  ascent variant true on every finite carrier; no finite search can separate
  the directions. On W = N, S = N u {t}, F(n) = n + 1, Phi(n) = n, m = 1, the
  ascent variant is false. The finding is correct and correctly classed as a
  limit of finite verification that the docstring never claims to exceed
  ("small counterexamples"). Not load-bearing: the proof uses
  well-foundedness of <, which is exactly what distinguishes the directions.
- **Finding 2 (tautological half of the converse leg).** For n != 1 with a
  finite hitting time, steps(C(n)) = steps(n) - 1 by the definition of the
  least hitting time, so the "potential drops" half cannot fail once the
  earlier all-reach half has passed. Correct, low severity. The leg tests
  the converse's non-vacuity on a Collatz example, not L24, and the docstring
  labels it as exactly that; no verdict rides on it. I record it as a finding
  for the integrator (section 5), not as a defect that makes the verdict
  unwarranted.
- **(e) reading.** From the frozen bytes: the statement field, `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` mention no claim ID other than
  `L24` (grep); `depends_on: []`. No premise; (e) is satisfied vacuously.

### 3.4 Verifier quotations (non-blind grader duty)

The card's Standing paragraph at `01e88d5a0` says a prior fresh-context review
"is described here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so it
warrants no tier", and that `Collatz.L24.claim` passes the axiom audit "but no
independent whole-statement fidelity audit of it is retained, so the kernel
proof does not raise the tier." Neither sentence asserts a warrant the record
lacks; the card is honest at the frozen revision. The new Standing sentence
written at integration must be checked against this report and this grade
(condition 3).

## 4. Verdict on the report

The report meets the whole contract, its independence record is sound
(one disclosed exposure, ruled immaterial above), its attacks are serious and
structurally varied, and its verdict of **refutation-failed** is warranted by
what I checked: the proof is complete and valid as filed, uses no more than
the stated hypotheses, and the author evidence and the reviewer's independent
leg rerun green from committed bytes with the reported counts. No finding is
load-bearing. **PASS.**

## 5. Conditions on filing

1. **Tier 1 only.** The card records tier 1 citing this grade and asserts
   none of its own; tier 2 remains blocked until an independent
   whole-statement fidelity audit of `Collatz.L24.claim` is reviewed, graded,
   and filed with the non-author clean-checkout Lean gate, as the card's
   Roadmap already says.
2. **Durable record.** The integrator files this report and grade under
   `collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/`
   identified by revision `01e88d5a0` and the paths above, with role-only
   attribution, and copies `work/independent_search.py` (standard library
   only; `python3 independent_search.py`, exit 0 = pass) there if the
   computational leg is retained. The planted-control copies may be retained
   as the witness for Findings 1 and P1-P5 or summarized; the two-line P3b
   diff (`main.py` lines 106 and 114, `(Phi[x], Phi[n])` to
   `(Phi[n], Phi[x])`) is the exact witness for Finding 1.
3. **Standing prose.** The card's Standing paragraph is rewritten to cite the
   frozen subject, this report, the independent leg, and this grade, replacing
   the sentence about the unrecorded earlier review; the integrator checks the
   new verifier-quotation sentence against the report's verdict and this
   grade, and the index page of the filed record states the `pyproject.toml`
   exposure and the immateriality ruling above.
4. **Findings to reconcile, not blocking.** Finding 2 (tautological second
   half of the converse-witness leg) and Finding 3 (Remark 4's side condition
   is stronger than needed) may be addressed in the evidence docstring and
   `_proof.md` at the author's discretion; neither changes the statement or
   the tier. Finding 4 (the `tools` import chain requires `typer` and
   `plasma-wiki`) is a packaging observation for the maintainers.
5. **Ledger.** Regenerate `collatz/lemmas.md` and `collatz/standing.md` after
   the tier change; do not hand-edit them.
