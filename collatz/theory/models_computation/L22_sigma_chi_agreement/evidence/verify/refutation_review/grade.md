---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/grade
title: Grade of the L22 refutation-charge review
desc: |
  Grade of the L22 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks,
  reruns of the author evidence, the reviewer's legs and planted controls, and
  the grader's own third-route residue DFS confirming every asserted integer;
  grade PASS, tier 1 for L22 on 2026-09-18 under two filing conditions (L20
  and L21 at tier 1 with no stale mark at filing; the card reconciled to the
  report's rulings), two repairs recommended, no tier 2.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# Grade of the L22 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this assignment.

- Report graded: `report.md` in this folder
  (`collatz/theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/report.md`).
- Subject: L22 (sigma/chi agreement through level 30), frozen on
  2026-09-18T14:25:53Z, read in a read-only worktree of the repository as
  it stood on that date (`git status` clean; nothing there was edited).
  Subject paths:
  `collatz/theory/models_computation/L22_sigma_chi_agreement/_index.md`
  (statement field, Conventions and Scope paragraphs),
  `.../L22_sigma_chi_agreement/_proof.md`,
  `.../L22_sigma_chi_agreement/evidence/_index.md`,
  `.../L22_sigma_chi_agreement/evidence/main.py`; premise statement fields
  and standing rows of L20 and L21.
- Reviewer's charge: refutation of the whole claim. Reviewer's verdict:
  **refutation-failed**.

## Grade: PASS

## Tier asserted: 1

This is a refutation-charge whole-claim review whose verdict is
refutation-failed and whose report meets the contract, so under
`wiki/verification.md` (Independence and the assignment; Grading and claim
standing) this PASS is the tier-1 acceptance. The card records tier 1 citing
this grade and asserts none of its own. No Lean declaration exists for L22, so
tier 2 is not in question and no clean-checkout Lean gate condition applies.

## 1. Contract check

Every required part is present and identifiable in the report.

- Subject block: reviewer role and model, charge, frozen commit (short and
  full id) and worktree, repository-relative paths, extraction contents and
  the cut applied, frozen-bytes check, read set outside the extraction, the
  explicit not-read list, and the location of the reviewer's code with rerun
  lines and runtimes. Present.
- Attacks run: eight, including a structurally distinct reproduction leg
  (word DFS, inverse-map residue construction, closed-form rho, direct orbit
  confirmation), an own-code scan, a verbatim rerun of the author evidence in
  both modes, nine planted controls, and a separate attack on the
  consequence parenthetical. Present.
- Numbered findings: four, each with severity and a load-bearing flag; none
  load-bearing. Present.
- (a) Restatement: preserves the map, both stopping notions, the quantifier
  `n >= 2, chi(n) <= 30`, the four asserted facts, the hard boundary at 30,
  and the conventions `sigma(1)` undefined, `chi(1) = 2`. Present and
  faithful to the frozen statement field.
- (b) Checklist verdicts: all seven canonical modes, all twelve named
  patterns, and the Collatz-specific 2-adic item each carry an explicit
  verdict or an explicit "not applicable". Twenty items, none silent.
  Present.
- (c) Weakest steps: three re-derived (rho >= 0 with the affine identity;
  strictness in Step 1; class-to-integer transfer). Present.
- (d) Strongest attack: explained with why it failed. Present.
- (e) Dependencies: L20 and L21 read from the frozen standing rows (proved,
  tier 1, no stale mark), the exact clauses consumed named, and the grader
  asked to confirm the live rows. Present.
- Verdict: refutation-failed, written in full. Present.
- Limitations: five, honest about the extraction cut and the unread L20
  proof page. Present.
- Independence facts: fresh context, allowed material, material actually
  read, frozen subject unchanged, no messages, no delegation, no search
  exposure, no edits to the worktree or main checkout. Present.

I confirmed the report's frozen-bytes claims myself: `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z are byte-identical to the extraction copies; `tools/` in
the worktree is the text of that date; the L20 and L21 statement fields in
the extraction match the front matter of those cards as of that date line
for line; the two standing rows match `collatz/standing.md` as of that date.
The extraction's `statement.md` is the card's `statement:` field plus its
Conventions and Scope paragraphs, exactly the cut the contract prescribes;
the card's Standing, Roadmap and tier text were not in it.

## 2. Independence check

- The report discloses no excluded communication, delegation, or search
  exposure, and states that only the extraction, the two law pages and the
  five shared `tools` files the evidence imports were read. Reading the
  shared package is necessary to rerun the evidence and exposes no
  author advocacy; the `git` reads listed (`cat-file`, `show` of the three
  L22 paths, `diff -- tools/`, `status`) expose nothing excluded.
- Content test against the excluded material I can see and the reviewer
  could not: the card's Standing paragraph as of 2026-09-18T14:25:53Z
  recounts an earlier unrecorded review that scanned to 2^22 and found both
  parentheticals "correct as stated". The report scans to 2^24, and its
  Finding 3 rules the convergence parenthetical imprecise as a flat
  non-implication, disagreeing with the recounted earlier review. Every
  number in the report is recomputed by the reviewer's own code, which I
  reran. Nothing in the report could only have come from excluded material,
  and no attack's direction follows the excluded text.
- Ruling: the review qualifies as independent. No materiality ruling is
  needed because no exposure occurred.

## 3. Mathematical check

I did not take the verdict on trust. I re-derived the two load-bearing steps
and reran the evidence and the reviewer's legs, then ran a third route of my
own.

**Step 1, sigma >= chi (re-derived).** For `n >= 2` with `chi(n) = j` and
`1 <= i < j`, minimality gives `3^{a_i} >= 2^i`, and equality is impossible
because `3^{a_i}` is odd and `2^i` is even for `i >= 1`, so `3^{a_i} > 2^i`.
The affine identity `T^i(n) = (3^{a_i} n + rho_i)/2^i` holds with
`rho_i >= 0` by induction: `rho_0 = 0`; an even step keeps `(a, rho)`; an
odd step gives `T^{i+1}(n) = (3(3^a n + rho)/2^i + 1)/2 = (3^{a+1} n +
3 rho + 2^i)/2^{i+1}`, so `rho' = 3 rho + 2^i >= 0`. Hence
`T^i(n) >= 3^{a_i} n/2^i > n` for every `i < j`, and no descent precedes
`chi(n)`. Sound; the reviewer's derivation agrees.

**Steps 2 and 4, class-to-integer transfer (re-derived).** By induction on
`i <= j`, `T^i(n + m 2^j) = T^i(n) + 3^{a_i} m 2^{j-i}`; the increment is
even for `i < j`, so the length-`j` parity word, `a_j` and `rho_j` are
constant on residue classes mod `2^j`. For a class first dipping at `j` with
data `(a, rho)` and `d = 2^j - 3^a > 0`, a member `n'` has
`T^j(n') < n'` iff `n' d > rho`, and `n' d - rho` is strictly increasing in
`n'`. Members exceeding 1 are at least `n_min`, so a positive margin at
`n_min` gives descent at step `j` for every member exceeding 1. Completeness:
for `n >= 2` with `chi(n) = j <= 30`, the truncation `n mod 2^{j-1}`
survives through `j - 1`, so the residue DFS (which lifts every survivor
mod `2^i` to both residues mod `2^{i+1}`, root included) reaches it at depth
`j - 1`; the dipping lift is the parity-0 lift and is recorded when
`3^a < 2^j` (the code's `elif bit == 0` branch, with equality impossible).
Uniqueness: `n` lies in one class mod `2^{chi(n)}`, and a class recorded at
another level has all members with that other `chi`. The words-to-residues
bijection (the "Terras bijection" citation) is needed only for the DP
cross-check, not for the theorem, exactly as the reviewer's Finding 1 says.
Sound. I also checked the code's `n_min` rule: residue 0 occurs only at
level 1 (`n_min = 2`) and residue 1 only at level 2 (`n_min = 5`), since
`chi(1) = 2` and the word is class-constant.

**Evidence rerun (verbatim, `PYTHONPATH` = the worktree).**
`python3 evidence/main.py --quick`: exit 0, `ALL CHECKS PASS (10 checks)`.
`python3 evidence/main.py`: exit 0, `ALL CHECKS PASS (12 checks)`, total
1,166,059, all anchors, unique tight point, scan to 2^20.

**Reviewer's legs rerun.** `indep_audit.py 30`: exit 0, 1,166,059 classes,
19 Beatty levels, DP identity, zero violations, tight point `(2, 1, 1, 1, 1)`,
all 1,166,059 classes orbit-confirmed plus 5,900 further members.
`step4_completeness.py` (to 2^22): every `n` with `chi(n) <= 30` lands in an
enumerated class at level `chi(n)`, none below its `n_min`, all 55,800
classes with `n_min <= 2^22` realized. `mutations.py`: all nine mutants
behave as the report states (M1, M2, M4, M5, M6, M8, M9 fail; M3 and M7
pass for the stated reasons). `indep_scan.py 16777216`: zero claim
violations, `sigma(1)` undefined, `chi(1) = 2`, no cap hits, maximum chi 287
at n = 13,421,671.

**Grader's third route** (`grader_audit.py 30` in this folder, exit 0,
50 s): a residue DFS that carries `x = T^j(r)` along the
tree using only the even-shift lift `T^j(r + 2^j) = T^j(r) + 3^a`, with no
rho recurrence, no closed-form rho and no inverse map; every first-dip class
is confirmed by iterating T from scratch at `n_min` (strict ascents before
level `j`, descent at `j`, odd count equal to `a`), and the margin is
recovered as `2^j (n_min - T^j(n_min))`, which equals `n_min d - rho` by the
affine identity. Result: 1,166,059 classes over exactly the 19 listed
levels; per-level minima identical to the reviewer's table and to the
statement's anchors (2, 4, 43,253,760, 24,159,191,040, the last being
`2^29 * 45`); zero violations; the literal least member fails to drop
exactly once, at level 2, residue 1, n = 1; 13,937,332 survivors at depths
0..29, matching the docstring's "13.9-million-node" figure. Three distinct
encodings (author's, reviewer's, mine) agree on every asserted integer.

**Findings checked.** Finding 1 (proof leans on L20's proof page for
elementary facts not in the premise statement fields): confirmed by reading
the L20 and L21 statement fields; the facts are elementary and re-derived
above, so not load-bearing. Finding 2 (`check_scan` treats double cap
exhaustion as agreement): confirmed by reading
`tools/core/orbits.py`, both functions return `None` at the cap and
`None != None` is `False`; the maximum chi below 2^20 is 183, far from the
1000 cap, so the reported coverage is real. Finding 3 (convergence
parenthetical): the cycle half is correct by the argument in Attack 6, which
I checked (a positive cycle not through 1 has an odd step, so `rho_L > 0`,
`2^L > 3^A`, `chi(m) <= L` finite while `sigma(m)` is undefined); the
"would not imply convergence" half is a wording note about an open
conjecture, outside the theorem. Finding 4 (per-level minima not monotone):
confirmed by my table (level 13 below level 12, 21 below 20, 24 below 23,
27 below 26). None of the four is a defect in the frozen statement or a gap
in its proof.

**Dependency standing.** L20 and L21: proved, tier 1, no stale mark in
`collatz/standing.md` as of 2026-09-18T14:25:53Z, and unchanged at the
main checkout's later HEAD as of 2026-09-18T19:46:23Z (rows identical;
no changes to either card folder between the two revisions; the only
stale rows there are L302 and L303). The (e) reading the reviewer used
is the applicable one.

## 4. Verdict on the report

The report meets the whole contract and its verdict of refutation-failed is
warranted by what I checked: both load-bearing steps re-derive, the author
evidence reruns clean from frozen bytes, the reviewer's structurally
distinct leg and my own third route reproduce every asserted number, and
the planted controls show each harness leg has a failing input.

## Conditions and notes for filing

1. Dependency standing at filing: L20 and L21 must still stand at tier at
   least 1 with no stale mark when the record is filed. Confirmed as of
   2026-09-18T14:25:53Z and as of 2026-09-18T19:46:23Z; if either falls
   to tier 0 by refutation before filing, this grade's (e) reading no
   longer holds and the acceptance must be re-read. A later fall for want
   of a retained record leaves the acceptance in force per the grading
   law.
2. Reconcile the card in the same change: the L22 card's Standing paragraph
   as of 2026-09-18T14:25:53Z recounts an earlier unrecorded review as
   finding both parentheticals "correct as stated"; this report's Finding 3
   rules the convergence half imprecise. The filed standing prose should
   quote this report's rulings, and the Roadmap tier item and front-matter
   tier should be updated together, per "Reconcile standing prose and
   roadmap items in the same change". The verification record identifies
   reviewer and grader by role and model only.
3. Recommended, not conditions on the tier: the two minor findings (cite
   L21's statement clauses and prove `rho >= 0` on the L22 proof page; make
   `check_scan` fail loudly on cap exhaustion with `chi is not None and
   chi == sigma`).
4. Retain with the record: the report, the reviewer's four scripts and
   `audit30.log`, and the grader's `grader_audit.py`, all in this folder
   under the evidence contract with the rerun lines given above.
