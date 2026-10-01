---
name: theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/grade
title: L25 grade (refutation-charge whole-claim review)
desc: |
  Grade of the L25 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, the grader's own re-derivation of the micro-claim and the odd
  case of (i)=>(ii) with a symbolic 2-adic spot-check, reruns of the
  author evidence and both reviewer legs; grade PASS, tier 1 asserted for
  L25 at 01e88d5a0, in force only while L24 stands at tier at least 1
  with no stale mark and L24's acceptance is filed first, with filing
  conditions.
tags: []
sources: []
created: 2026-09-18T05:06:00Z
updated: 2026-09-18T05:06:00Z
---

# L25 grade (refutation-charge whole-claim review)

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this assignment.

- Subject: L25 (reaching-one equivalence across C, T, Syr, with the
  certificate-transfer corollary), frozen at revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), paths
  `collatz/theory/spine_potential/L25_reaching_one_equivalence/_index.md`
  (statement field), `_proof.md`, `evidence/_index.md`, `evidence/main.py`;
  premise statement field of
  `collatz/theory/spine_potential/L24_windowed_descent_schema/_index.md`;
  L24 and L25 rows of `collatz/standing.md`.
- Report graded: `report.md`, filed beside this grade under
  `collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  refutation-failed).
- Law read: `wiki/verification.md` (Independence and the assignment; Report
  contract; Grading and claim standing; Audit checklist; Collatz-specific)
  and `wiki/anatomy.md` section `## Tiers`, both at `01e88d5a0`.

## Grade: PASS

Tier asserted: **tier 1** for the whole statement field of L25 at
`01e88d5a0`, in force under the condition in 'Dependency reading' below.
This PASS is the tier-1 acceptance under the verification contract; the card
records the tier citing this grade and asserts none of its own.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, independence facts, frozen commit
  and repository-relative paths, exact claim scope and convention, reviewer
  code location and rerun instructions (verbatim author rerun line, both
  modes; independent leg with bound and runtime). Present.
- Independence section: separation from authorship, allowed vs. actually
  read material, frozen-subject-unchanged check (blob ids of the three
  committed files), excluded exposure disclosure, assignment content received
  beyond the extraction. Present.
- (a) Restatement: preserves 'for every integer n >= 1', k >= 0 orbit
  convention, the definitions of C, T, Syr, v, odd(n), and the corollary as a
  conditional with L24's hypothesis spelled out at both instantiations.
  Present and faithful (re-mapped against the statement field, see 3).
- (b) Checklist verdicts: all seven canonical modes plus the Collatz-specific
  2-adic conjugacy item, and all twelve named patterns, each with an explicit
  verdict or an explicit 'inapplicable'; the two neighboring disciplines are
  addressed. Present and complete.
- (c) Weakest steps: three re-derived (micro-claim v(n) <= k; odd case of
  (i)=>(ii); the two L24 instantiations). Present.
- (d) Strongest attack: two routes on the micro-claim and a secondary
  quantifier attack, each with why it failed. Present.
- (e) Dependencies: table of consumed rows (L24 only), load-bearing scope
  (corollary only), reading used (frozen rows at `01e88d5a0`) and both the
  current and prospective readings, as the contract requires when a
  dependency's grade is pending. Present.
- Numbered findings (six, each with severity and load-bearing flag); verdict
  written in full as refutation-failed; limitations; independence facts
  summary. Present.

Assignment check: the frozen statement, proof and evidence name no claim id
other than L24 (confirmed by reading them); the assignment omitted no consumed
row. The extraction's three committed files blob-match
`git ls-tree 01e88d5a0` (MATCH for `_proof.md`, `evidence/_index.md`,
`evidence/main.py`); the `statement.md` and `premises/L24_statement.md` cuts
equal the two cards' `statement:` fields verbatim; `standing_rows.md` equals
the L24 and L25 rows of `collatz/standing.md` at `01e88d5a0`. Subject defect:
none.

## 2. Independence check

- The report identifies the reviewer by role and model only.
- Disclosed read set: the six extraction files, `wiki/verification.md`, and
  `wiki/anatomy.md` lines 280-322 (`## Tiers`; confirmed those are the
  section's bounds at `01e88d5a0`). `tools/` not opened (the evidence imports
  only `sys`; confirmed). No tree search, no messages, no delegation.
- Content test: nothing in the report could only have come from excluded
  material. The card's Standing text describes an earlier unretained review
  ('precision repairs', 'identity fuzzing', 'high-valuation corner family'),
  the Lean declaration `Collatz.L25.claim` and its named parts, and the
  'folklore' framing; none of these phrases or facts appears in the report.
  The report's mentions of `evidence/verify/` are the law page's term. The
  one item received beyond the extraction (that L24 'is reviewed in the same
  wave' with a pending grade) is disclosed; it carries no mathematical
  content and is exactly the dependency-standing instruction the contract's
  assignment item 6 requires. Materiality: immaterial; no ruling beyond this
  note is needed.
- Extraction left unchanged: confirmed (`evidence/` holds only `_index.md`
  and `main.py`, timestamps from extraction time; no `__pycache__`).

## 3. Mathematical check (not taken on trust)

Re-mapped the restatement against the statement field: hypotheses (the four
map definitions, 'for every integer n >= 1', orbit = {F^k(n) : k >= 0}) and
conclusion (three-way equivalence; corollary conditional on L24's hypothesis
at (Z_{>=1}, T, 1) or (odd Z_{>=1}, Syr, 1), concluding 'every C-orbit on
Z_{>=1} reaches 1') all match. No quantifier or convention drift.

Re-derived the two load-bearing steps myself:

1. Micro-claim in (ii)=>(iii). For odd n and 1 <= i <= v := v2(3n+1),
   T^i(n) = (3n+1)/2^i (first step is the odd rule; for i < v the value is
   even so the next step halves). If T^k(n) = 1 with 1 <= k < v then
   3n+1 = 2^k, so v2(3n+1) = k < v, contradiction. Hence v <= k, and
   T^{k-v}(Syr(n)) = T^k(n) = 1 with 0 <= k-v < k because v >= 1 (3n+1 is
   even). The inductive hypothesis at k-v applies to the odd start Syr(n),
   whose odd part is itself; Syr(n) lies on the Syr-orbit of n = odd(n). The
   proof text says exactly this. Sound.
2. Odd case of (i)=>(ii). For odd n != 1, n >= 3 and C(n) = 3n+1 >= 10, so
   C^1(n) != 1 and k >= 2; C(n) is even so C^2(n) = (3n+1)/2 = T(n), hence
   C^{k-2}(T(n)) = C^k(n) = 1 with k-2 < k. Even case: T(n) = C(n), k-1.
   Base k = 0 gives n = 1. Sound. The two inclusion directions ((ii)=>(i),
   (iii)=>(ii)) are plain inductions along the orbit and assume nothing about
   reaching 1.

Corollary typing, re-checked: T maps Z_{>=1} into itself (n/2 >= 1 for even
n >= 2; (3n+1)/2 >= 2 for odd n); Syr maps odd Z_{>=1} into odd Z_{>=1}
(3n+1 >= 4 is even and its full 2-part is divided out); 1 lies in both sets.
L24's conclusion 'for every n in S some F^k(n) = t, k >= 0' is (ii) for all
n >= 1, resp. (iii) for all n >= 1 via odd(n) in S; (ii)=>(i) and
(iii)=>(ii)=>(i) give (i) for all n >= 1, which is the corollary's conclusion.
The corollary's antecedent is an explicit hypothesis and is assumed, not
asserted; the statement field presents it as a conditional. Correct.

Reruns from the frozen worktree and the reviewer's scratch:

- Author evidence, verbatim line
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py`
  from the claim's `evidence/` at `01e88d5a0`: exit 0, BOUND 200000, 3.4 s;
  `--quick`: exit 0, BOUND 20000, 0.34 s. Python 3.13.12. Matches the
  docstring's stated bounds and runtimes and the report's rerun record.
- Reviewer's `independent_leg.py 1000000`: exit 0, `independent leg:
  PASS for n <= 1000000`, 35.3 s. Its route differs structurally from
  `main.py` (explicit orbit lists, set inclusions, explicit index map,
  step-count arithmetic, minimal-step-count micro-claim, bit-trick
  valuations) as the report claims.
- Reviewer's `planted_controls.py` against the extraction's `main.py`
  (bytecode writing disabled): outcomes A-F reproduce exactly as logged
  (A, B, C, E, F fail as expected; D passes, showing the UNKNOWN verdict is
  the reach-1 leg's only teeth). The extraction was left untouched.
- Grader's own spot-check (`spot_check.py`, filed beside this grade; symbolic
  2-adic route: for every k <= 60 with 3 | 2^k - 1, n = (2^k-1)/3 has v2(3n+1) = k
  exactly; direct boundary check for odd n <= 2*10^6; odd-case fusing and
  C(n) != 1 for odd n >= 3 to 2*10^6; minimal-C-count descent
  kC(T(n)) = kC(n) - 2 for odd n <= 200000; T and Syr typing): PASS.

Findings 2-5 of the report are confirmed as stated and are not load-bearing:
`check_agreement` tests reach-1 but not the equivalence structure (the proof
does not rest on it; `check_fusing` and `check_microclaim` test the proof's
identities to BOUND); Remark 2's guard phrasing is looser than needed (either
`n != 1` or `k >= 1` suffices; the proof body is correct); the parenthetical
'Syr(1) = 1 keeps the space invariant' under-justifies invariance, which holds
by construction; `evidence/_index.md` carries a literal `...` as the
`main.py` description. None affects the verdict.

Verifier-quotation check (grader's, not the blind reviewer's): the card's
Standing paragraph describes an earlier review as unretained and warranting
no tier, and asserts tier 0; that is a disclosure, not a quotation of a
retained ruling, and it does not overstate. The `lean:` field
`Collatz.L25.claim` exists in `lean/Manifest.json` at `01e88d5a0` with parts
`equivalenceCT`, `equivalenceTSyr`, `transferT`, `transferSyr`; the axiom
audit was not rerun here and is not needed for a tier-1 grade.

Verdict warranted: the claimed proof of the whole statement field survived
the commissioned attacks; refutation-failed is correct.

## 4. Dependency reading (part (e))

Consumed rows: L24 only, load-bearing for the corollary and for nothing else
(the three equivalences cite no claim). In the live ledger at `01e88d5a0`
L24 stands at status proved, tier 0, no stale mark. L24 is under
refutation-charge review in the same wave; its report (verdict
refutation-failed, no premises consumed) is written but its grade is not yet
filed at the time of this grade.

Ruling on the applicable reading: the contract's rule for separate reports
accepted together applies. Grade and promote L24 first, then L25, and record
that ordering on both cards. Accordingly this tier-1 acceptance is written
conditional on L24's standing and is governed by that condition:

- If L24 stands at tier >= 1 with no `standing: stale` mark in the live
  ledger when L25 is integrated, part (e) passes for the whole statement
  field and this acceptance is in force; L25 records tier 1 citing this
  grade.
- If L24 does not reach tier 1 (its grade is not PASS, or its acceptance is
  not filed first), the current reading governs: the corollary's
  load-bearing citation is tier 0, part (e) fails for the statement field as
  a whole, and L25 stays at tier 0 with this grade on file and its card
  disclosing that the acceptance awaits L24. The three equivalences carry no
  premise, but the statement field is one claim and takes no partial tier.

## Conditions

1. Integration order: L24's acceptance is filed and its tier recorded before
   L25's; both cards record the ordering. L25's tier 1 is in force only while
   L24 stands at tier >= 1 with no stale mark in the live ledger.
2. Durable record: file the reviewer's report and this grade under
   `collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/`,
   with the reviewer's `independent_leg.py`, `planted_controls.py` and their
   logs retained beside them (the report cites them as its computational
   legs; a scratch-only copy does not satisfy the recomputation requirement).
   The filed copies must cite the retained repository paths, not the scratch
   paths (which carry a session identifier), and must keep the subject
   revision `01e88d5a0`, the paths, scope, dates and verdict.
3. The card's Standing paragraph names the reviewer and the grader by role
   and model only, cites this grade for the tier, and asserts no tier of its
   own. The evidence index carries no sentence recounting this review that
   the next blind reviewer would read.
4. Not a condition, for the integrator: the `...` placeholder description on
   the `main.py` link row in `evidence/_index.md` (report Finding 5) is a
   generated index row and should be fixed at its source, separately from
   this acceptance.
