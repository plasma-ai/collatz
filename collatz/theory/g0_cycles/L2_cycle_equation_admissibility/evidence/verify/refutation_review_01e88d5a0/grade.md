---
name: theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/grade
title: L2 grade
desc: |
  Grade of the L2 refutation-charge whole-claim review at subject
  revision 01e88d5a0 by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks, reruns of the
  author evidence, the reviewer's leg and the planted controls, and the
  grader's own third-route re-derivations (matrix-product composite,
  exchange argument for (c)); grade PASS, verdict refutation-failed
  confirmed, tier 1 asserted with filing conditions; tier 2 declined.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L2 grade

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this
assignment.

- Report graded:
  `collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- Subject: revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), paths under
  `collatz/theory/g0_cycles/L2_cycle_equation_admissibility/`: the
  `statement:` field of `_index.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`; standing row of L2 from `collatz/standing.md` at
  that revision. Law read: `wiki/verification.md` (whole page),
  `wiki/anatomy.md` "Tiers".
- Review kind: refutation-charge whole-claim review (not a Lean
  fidelity audit).

## Grade: PASS

## Tier asserted: 1

Under the tier law and the verification contract ("a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed
is that acceptance"), this PASS is the tier-1 acceptance of L2 at
revision `01e88d5a0`. The card records tier 1 citing this grade and
asserts none of its own.

Tier 2 is declined: no independent whole-statement fidelity audit of
`Collatz.L2.claim` was commissioned or performed; the report says so
in its Limitations.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, independence facts, frozen
  revision (verified to resolve), repository-relative paths, exact
  claim scope and convention (shortcut T on the nonzero integers,
  0-indexed positions, whole statement field including (a)-(d) and the
  closing sentence), independent code location and rerun line, author
  evidence rerun record. Present.
- Independence section: separation from authorship, allowed and
  actually read material, subject unchanged, no excluded communication
  or search exposure. Present.
- (a) Restatement in the reviewer's words with quantifiers, scope and
  convention. Present and faithful to the frozen statement field (I
  re-mapped it clause by clause; see section 3).
- (b) Checklist verdicts: all seven canonical modes, all twelve named
  patterns, and the Collatz-specific 2-adic conjugacy item each carry
  an explicit verdict or an explicit "not applicable". Present.
- (c) Weakest steps: three, re-derived. Present.
- (d) Strongest attack, and why it failed. Present.
- (e) Dependencies and dependency standing: `depends_on: []`; L3 and
  L5 classified as pointers, not premises. Present.
- Attacks: eleven, enumerated. Numbered findings: four. Verdict spelled
  in full. Limitations. Independence facts. All present.

No part is missing, so the contract is met.

## 2. Independence check

From the report's own disclosures: the reviewer read the five
extraction files, `wiki/verification.md`, `wiki/anatomy.md` "Tiers",
and the shared package files in `tools/` needed to run and audit the
evidence program (`__init__.py` files, `core/words.py`,
`core/harness.py`, `core/maps.py` lines 1-140). It did not read the
card body, other cards, research pages, `evidence/verify/`, reviews,
grades, the Lean tree or the ledger; it ran no tree search; it received
no messages and delegated nothing; it wrote only under a scratch folder
outside the repository.

Ruling on the `tools/` reading: `tools/` is the shared package the
frozen evidence program imports, so it is a required input of the
evidence, not excluded material. I grepped `tools/` for L2-specific
content and found none. Exposure is immaterial.

Content test: nothing in the report could only have come from excluded
material. The Lean name `Collatz.L2.claim` is in the supplied standing
row; L3 and L5 appear in `_proof.md`; the count "47 at length <= 12"
is the `--quick` output; the negative even minima -10 and -136 are
computed. The attacks are directed at the statement's own clauses, not
at anything the card's Standing text or a sibling verdict would supply.

Independence is met.

## 3. Mathematical check (not taken on trust)

Subject integrity: `diff` of the extraction's `_proof.md`,
`evidence/_index.md` and `evidence/main.py` against the worktree at
`01e88d5a0` shows no differences; `statement.md` is the verbatim
`statement:` field; `standing_rows.md` is the verbatim L2 row.

Author evidence rerun (pyenv `python3` 3.13.12,
`PYTHONPATH` set to the frozen worktree's root,
`PYTHONDONTWRITEBYTECODE=1`): full mode `ALL CHECKS PASS (17 checks)`,
exit 0, 0.20 s; `--quick` `ALL CHECKS PASS (17 checks)`, exit 0.
Matches the report and the docstring's reproducibility claims.

Reviewer leg rerun (`independent_leg.py`): all nine checks ok,
exit 0, 137 s. Matches the report (~135 s, exit 0).

Planted mutations rerun: m1 (1-indexed rho) exit 1 with the four cycle
equation failures; m2 (loosened upper bound) exit 1 at n=1, k=1; m5
(`k >= 0`) exit 0, `ALL CHECKS PASS`. Matches the report and confirms
finding 3.

Load-bearing steps re-derived by me, by a route different from both
author and reviewer (`grader_check.py`, exit 0, 136 s):

1. **Cycle equation, (a), (b).** I represent the affine composite along
   a word as an explicit integer triple (A, B, D) built by matrix
   product, with A = 3^k and D = 2^n, so a closed loop reads
   x (D - A) = B. On all 47 (x, n) pairs with T^n(x) = x, n <= 12,
   0 < |x| <= 3000, B equals the positional sum sum_i 3^{k-i} 2^{q_i}
   and x (2^n - 3^k) = B; k >= 1 throughout; 2^n > 3^k iff x > 0. By
   hand: Lemma A's step is x_{j+1} = (3^{v_j}(3^{a_j} x_0 + rho_j)/2^j
   + v_j)/2 = (3^{a_j+v_j} x_0 + 3^{v_j} rho_j + 2^j v_j)/2^{j+1}, and
   the recurrence rho_{j+1} = 3^{v_j} rho_j + 2^j v_j is the positional
   sum because each earlier exponent of 3 grows by v_j and index j
   contributes 2^j iff v_j = 1. Closing at j = n gives the equation.
   (a): k = 0 gives x_0 (2^n - 1) = 0 with x_0 != 0, impossible for
   n >= 1. (b): all k >= 1 terms of rho are positive, so the sign of
   x_0 is the sign of 2^n - 3^k. Sound.
2. **(c) with both equality characterizations.** Exchange argument:
   moving one odd position q_i up by one, when admissible, strictly
   increases rho because 2^q is strictly increasing and the other
   terms are unchanged; therefore every admissible set other than
   all-first can be moved strictly down toward all-first and every set
   other than all-last strictly up toward all-last, so the two closed
   forms are the min and max and each extremizer is unique. Verified
   exhaustively for n <= 11, k = 0..n, including the k = n and k = 0
   edges. The closed forms follow from
   sum_{i=1}^k 3^{k-i} 2^{i-1} = 3^k - 2^k. Sound; the two "iff"
   sentences hold.
3. **(d).** On the one positive cycle with an element <= 10^5 ({1, 2}),
   the minimum is odd, q_1 = 0, x_min (2^n - 3^k) = rho with
   2^n - 3^k = 1 > 0, and the transported bounds hold. The hypothesis
   Z+ is load-bearing: the negative cycles have even minima -10 and
   -136 (computed). The proof's argument (an even positive minimum
   would have T(x_min) = x_min/2 a smaller positive cycle element)
   needs only x_min > 0. Sound.
4. **Closing sentence and the proof-page remark.** The realizer of
   (1, 1, 0) is -5 (computed), so integrality alone does not give a
   positive cycle; every nonzero integral realizer with n <= 10 is
   T^n-periodic with true parities equal to its word. The 2-adic
   descent argument is correct: at the first mismatch the numerator
   3^{v_j} y_j + v_j is odd, so v2(y_{j+1}) = -1, and for v2(y) < 0
   adding v in {0, 1} leaves v2 unchanged while the halving lowers it,
   so the iterates never return to an integer.

Restatement (a) re-mapped against the frozen statement field: map and
domain, traversal period n >= 1 not necessarily minimal, k odd steps at
0 <= q_1 < ... < q_k <= n - 1, the equation, (a) k >= 1 and n >= 1,
(b) both signs, (c) both bounds and both iff's, (d) minimal period, Z+,
rotation to x_min, x_min odd, q_1 = 0, value formula, transported
bounds, and the closing necessary-condition sentence. Every hypothesis
and every conclusion of the statement appears in the restatement with
the same quantifiers; nothing is added or dropped.

Findings 1-4 checked: finding 1 (the proof's "(d) upper bound not
attained" one-liner needs k < n, which (b) supplies since 3^k >= 2^k)
is correct and not in the statement field; finding 2 ("admissible"
defined in the setup sentence and in the proof) is correct and
harmless; finding 3 (two harness legs cannot fail) is confirmed by m5;
finding 4 (the "..." placeholder in `evidence/_index.md`) is confirmed
by reading the file. None is a defect in the frozen statement or in a
load-bearing proof step.

Dependency standing at grading: `depends_on: []`. In the live ledger at
`01e88d5a0`, L3 stands proved at tier 2 and L5 proved at tier 0. I
confirm the reviewer's classification: (b)'s proof is complete without
L3 (L3 is cited only "for the instance checks"), and L5 is a forward
pointer inside the (e) caveat paragraph, which asserts nothing. No
premise is consumed, so no tier-0 load-bearing citation exists and (e)
is satisfied without condition on either row.

## 4. Verdict on the grade

The report meets the contract, the independence record is clean, and
its verdict **refutation-failed** is warranted by what I checked: the
frozen statement's every clause was re-derived by the reviewer and by
me by separate routes, the author evidence and the reviewer's leg both
rerun green from the frozen bytes, and no counterexample or unsupported
load-bearing inference exists in the statement or proof. **PASS.**

## Conditions

1. **Durable filing.** The reviewer's independent leg
   (`work/independent_leg.py`) and its seven planted-control mutations
   (`work/mutations/m1..m7`), together with the report and this grade,
   must be filed under
   `collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/`
   at integration, identified by revision `01e88d5a0` and the paths
   above. A scratch-only implementation does not satisfy the
   recomputation requirement; the acceptance is read at that filing.
   The grader's spot-check (`grader_work/grader_check.py`) may be filed
   alongside.
2. **Card standing.** The card records tier 1 citing this grade and
   asserts no tier of its own; it names the reviewer and the grader by
   role and model only (fresh-context session, Claude Fable 5.1, each)
   and quotes the verdict word in full.
3. **Subject fixity.** The acceptance covers the statement field,
   proof and evidence bytes at `01e88d5a0`. Addressing findings 1, 2
   and 4 (a one-line `k < n` note in `_proof.md` (d), an explicit
   definition of "admissible" in the statement, the `main.py` link
   description) and finding 3 (harness coverage) is optional and
   non-blocking, but any change to the statement field is a new subject
   needing its own review, and the card's standing line must say
   whether the current text is the reviewed text.
4. **Tier 2 remains open.** Promotion to tier 2 needs a separate
   whole-statement fidelity audit of `Collatz.L2.claim` under the
   contract, with the non-author clean-checkout Lean gate at promotion.
   Nothing in this grade bears on Lean fidelity.
