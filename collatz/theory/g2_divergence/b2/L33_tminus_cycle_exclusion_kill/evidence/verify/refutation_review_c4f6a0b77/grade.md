---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review_c4f6a0b77/grade
title: 'Grade: L33 (T-minus cycle-exclusion kill), refutation-charge whole-claim review'
desc: |
  Grade of the L33 refutation-charge whole-claim review at revision
  c4f6a0b77 by a separately spawned fresh-context session (Claude Fable
  5.1): contract and independence checks with the content test,
  re-derivations of Steps 1-4, (b) and (c), reruns of the author evidence,
  the reviewer's checks and the planted controls, the grader's own
  integer-route checks and the live dependency reading; grade PASS, verdict
  refutation-failed warranted, tier 1 asserted with four conditions.
tags: []
sources: []
created: 2026-09-18T13:38:46Z
updated: 2026-09-18T13:38:46Z
---

# Grade: L33 (T-minus cycle-exclusion kill), refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1;
  distinct from the author and from the reviewer, given only this assignment.
- **Report graded:** `report.md` in this folder (in the reviewer's scratch
  folder at grading time, its programs under `work/` beside it; filed flat
  here) (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Subject:** L33 frozen at revision c4f6a0b77
  (c4f6a0b771395d71e2b878808c0170387a44842f), read in the read-only review
  worktree (HEAD resolves to that commit, status clean). Repository-relative
  paths:
  `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md`
  (`statement:` field and the `**Honesty and scope.**` paragraph),
  `.../L33_tminus_cycle_exclusion_kill/_proof.md`,
  `.../L33_tminus_cycle_exclusion_kill/evidence/_index.md`,
  `.../L33_tminus_cycle_exclusion_kill/evidence/main.py`; premise
  `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md`
  (`statement:` field) and the L32 and L33 rows of `collatz/standing.md`.
- **Grade:** **PASS**.
- **Tier asserted:** tier 1. Under `wiki/verification.md` (Independence and
  the assignment; Grading and claim standing) a PASS grade on a
  refutation-charge whole-claim review whose verdict is refutation-failed is
  the tier-1 acceptance. The card records tier 1 citing this grade and the
  report and asserts no tier of its own. No Lean declaration exists for L33,
  so tier 2 is not in question.

## 1. Contract check

Every required part of the report contract is present and identifiable:

- Subject block: reviewer role and model, frozen revision (short and full),
  worktree, the extraction folder with each file mapped to its
  repository-relative path at c4f6a0b77, the exact claim scope and convention
  (clauses (a), (b), (c), the bracketed map convention, the scope paragraph),
  the reviewer's code location with rerun instructions, and the author
  evidence rerun line. Present.
- Independence section. Present.
- (a) Restatement in the reviewer's own words with quantifiers, scope
  conditions and the convention. Present; I checked it against the statement
  field clause by clause and found no quantifier weakened or dropped.
- Attacks: fourteen named attacks, each with an outcome. Present.
- (b) Checklist verdicts: every canonical failure mode, every named pattern,
  the Collatz-specific 2-adic item, and the two neighboring disciplines each
  carry an explicit verdict or an explicit "not applicable". Present.
- (c) Weakest steps: three re-derived. Present.
- (d) Strongest attack, with why it failed. Present.
- (e) Dependencies: table with status, tier, standing mark and role, plus the
  circularity check. Present.
- Numbered findings (five) with severity and load-bearing status. Present.
- Verdict spelled in full. Present.
- Limitations. Present.
- Independence facts. Present.

Extraction cut: the extraction carries the statement field, the scope
paragraph (allowed: the extraction rule sends Conventions and Scope paragraphs
with the statement; the preparer's note discloses the append and I confirmed
the paragraph is byte-identical to the card), the proof, the evidence index
and program (no `evidence/verify/` exists for L33 at c4f6a0b77 and the
evidence index recounts no earlier review), the premise statement and the two
standing rows. I diffed the extraction's `_proof.md`, `evidence/_index.md`
and `evidence/main.py` against the worktree: identical. The consumed-row list
derived from the frozen bytes is exactly {L32}: the statement field and the
proof name no other claim. The scope paragraph mentions L34 as a pointer to a
separate witness; nothing in the statement or proof consumes it, so it is not
an (e) citation. The report's sentence "no other claim is named in the
statement or proof" is accurate.

## 2. Independence check

From the report's own disclosures: the reviewer read the extraction folder,
`wiki/verification.md`, `wiki/anatomy.md` (Evidence, Tiers),
`tools/__init__.py` and `tools/core/harness.py` (the harness the evidence
imports, needed to rerun it), and nothing else; no messages received or sent,
nothing delegated, no tree search; nothing written outside the review folder.
The excluded material (the card's Significance, separating-datum, How to
verify, Standing and Roadmap text, other cards, research pages, the L32
proof) was declared unread.

Content test: nothing in the report could only have come from excluded
material. The card's Standing paragraph describes an earlier unrecorded
review (orbit classification to 10^6, j = 3 and j = 4 systems, a shifted
offset probe); the report's attacks are on a different footing (28 random
(Nd) tables at j = 2..5 built by solving the (Nd) condition, 12 non-(Nd)
controls, stopping times on every cycle element, injectivity brute force at
m in [j, j+4], odd-range Ax3) and its findings (the false stopping-time
sentence, the unfixed N, the (c) phrasing, leg 4's divisible N, the
"self-map" nit) appear nowhere in the card text. The report's knowledge of
L34, 5n+1 and the "cycle component of B" traces to the allowed scope
paragraph. No isolation breach is disclosed and none is evident. Independence
is met.

## 3. Mathematical check (my own, not taken from the report)

Re-derivations of the load-bearing steps against the frozen proof:

- **Step 2, (Nd) case (the strongest attack surface).** Odd classes r, r'
  mod 2^(m+1), m >= j, with equal tau_m-images mod 2^m and r != r' mod 2^j.
  Doubling gives 3r + b(r) = 3r' + b(r') mod 2^(m+1). Reducing the equal
  images mod 2^j is legal since m >= j. Let rho = r mod 2^(j+1); r and rho
  share the offset (it depends on r mod 2^j), so 3r + b(r) = 3rho + b(rho)
  mod 2^(j+1), and halving two even integers congruent mod 2^(j+1) gives
  congruence mod 2^j. So the tau_m-image of r mod 2^j is the (Nd)-image of
  rho, likewise for r'; (Nd) forces rho = rho' mod 2^(j+1), so r = r' mod 2^j,
  contradiction. The same-offset case is 3(r - r') = 0 mod 2^(m+1) with 3
  odd. Injective between two sets of size 2^m, hence bijective (the proof's
  "self-map" is a misnomer; Finding 5 is right and harmless). Sound.
- **Step 1 and Step 3.** T_b(n) mod 2^m = tau_m(n mod 2^(m+1)) for m >= j
  because the parity and (when odd) the offset of n are fixed by n mod
  2^(m+1) and exact halving carries a congruence mod 2^(m+1) to one mod 2^m.
  Iterating from modulus 2^(k+j) down to 2^j reads k parities at moduli
  2^(k+j), ..., 2^(j+1), all >= 2^(j+1), so V_k(n) = V_k(n mod 2^(k+j)).
  The induction on k pulls the 2^j realizers of w back through the
  parity-w0 bijection of Step 2 (m = k + j >= j) to exactly 2^j realizers of
  (w0, w); the base k = 0 is all 2^j classes. Uniform in k and j. Sound.
- **Step 4.** count(w, N) is a sum over the 2^j realizing classes mod
  M = 2^(k+j) of a count in {floor(N/M), ceil(N/M)}; each is N/M + eps with
  |eps| < 1, so |count(w, N) - N/2^k| < 2^j <= 2^j + 1 for every k >= 0 and
  N >= 1; L32's Ax3 follows since 2^j + 1 <= (2^j + 1) N^(1/2). Ax1:
  count(N) = N exactly on X = Z_{>=1}, C0 = 1. Ax2: even error 0; odd error
  |b|/2 <= (1 + max|b|)/2 = C1 >= 1 since b is odd. Class-A tuple
  requirements met with (WD). Sound.
- **(b).** 1 -> 1; 5 -> 7 -> 10 -> 5; 17 -> 25 -> 37 -> 55 -> 82 -> 41 -> 61
  -> 91 -> 136 -> 68 -> 34 -> 17, minimal period 11; disjoint; (WD) for
  T_minus since (3n - 1)/2 >= 1 for odd n >= 1; 5 * 2^m halves to 5 and stays
  in {5, 7, 10}, never 1. Sound.
- **(c).** Over members with point set in Z_{>=1} containing 1, "Q entails
  P" means every such member satisfying Q satisfies P. T_minus is such a
  member, satisfies every Q true throughout class A (it is in class A by
  (a) + (b)), and fails both targets by (b). The "in particular" sentence
  applies this to Q = L32(i) and (ii), which needs L32's theorem (tier 1);
  its "cannot exclude" reads "from the statistics alone", as the scope
  paragraph says. Sound.

Reruns and computation (exact integer arithmetic, standard library only):

- Author evidence at the frozen path, `--quick` and full: exit 0, 18 checks
  each, matching the docstring's "Exit 0 iff all checks pass".
  `main.py` imports only `sys` and `tools`.
- Reviewer's `work/independent_checks.py`: reproduced; 19 checks pass and
  the final deliberate scope-sentence test fails (exit 1 by design), exactly
  as the report says.
- The four planted controls: I diffed each against `work/unmodified_copy.py`
  (itself identical to the frozen `main.py`); each is the one-token mutation
  the report describes, and each fails as reported (1, 2, 3 and 2 failures;
  exit 1), while the unmodified copy exits 0.
- My own checks (`grader_checks.py` beside this file, at grading time
  `grader_work/grader_checks.py`; integer iteration only, tables the reviewer
  did not use): an exhaustive j = 2 sweep over all 54 (WD) offset tables with
  odd offsets in [-9, 9] finds the uniform 2^j count at k <= 5 exactly on the
  27 (Nd) tables and on none of the 27 non-(Nd) tables; a searched (Nd) table
  at j = 4 with five distinct offsets passes Step 2 (m = j..j+3), Step 3
  (k <= 5) and the strict |count(w, N) - N/2^k| < 2^j bound at seven
  non-multiples of 2^(k+j) for every word; the T_minus arithmetic above; and
  sigma on all fifteen cycle elements. (My first j = 4 table, chosen by hand,
  failed (Nd) and so tested nothing about the claim; the searched table
  replaced it.)

Findings: Finding 1 is true. With sigma(x) = min{k >= 1 : T^k x < x}, the
cycle minima have sigma(1) = sigma(5) = sigma(17) = infinity, so the scope
paragraph's "whose nontrivial cycles live inside the finite-stopping-time set"
and the proof's matching consistency remark are false as written; sigma(10) =
1 is true, and every non-minimal cycle element has finite sigma (7: 2, 10: 1,
25: 10, 37: 8, 55: 2, 82: 1, 41: 5, 61: 4, 91: 2, 136: 1, 68: 1, 34: 1). The
sentence is not a clause of the statement field, is not used by clauses
(a)-(c), and the proof marks the remark "not needed for the proof"; the
consistency point it was making (L32(i) is a density statement and the cycle
minima are a finite set) survives the correction. It does not refute the
claim as stated, so the verdict refutation-failed is warranted, and it is a
false sentence in reviewed bytes that must be corrected (Condition 2).
Findings 2 (N unfixed but forced to Z_{>=1} by (WD) and s : X -> Z_{>=1}),
3 (phrasing of "B(T_minus) is infinite with three disjoint cycles"), 4 (leg
4's N divisible by 2^(k+j) makes the rounding term zero; the leg still fails
on a non-uniform count) and 5 (the "self-map" wording) are confirmed and
non-blocking.

## 4. Dependency standing, live reading

The reviewer could not read the live ledger; I applied it. At grading the
main checkout is at c4f6a0b77 with a clean status, so the live ledger is the
frozen ledger: L32 is `proved`, tier 1, no `stale` mark in
`collatz/standing.md` or on its card, and its retained record exists at
`collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/`
(report, grade, independent checks, planted controls, captured outputs).
L32 is used as definitional material for (a) (the definitions are
well-defined without L32's theorem) and as a tier-1 theorem for the "in
particular" sentence of (c). L32's `depends_on` is empty and its card states
its proof cites no claim, so there is no circularity. (e) is satisfied under
the live reading.

## 5. Conditions

1. **Premise standing at filing.** L32 must stand at tier >= 1 with no
   `stale` mark in the live ledger when the acceptance is filed (true at
   c4f6a0b77). If L32 later falls to tier 0 for want of a retained record,
   this acceptance stays in force and the card discloses L32's live
   standing; if L32 is refuted or its proof fails, L33 becomes stale, since
   the "in particular" sentence consumes L32's theorem.
2. **Finding 1 correction and disclosure.** The false sentence in the card's
   `**Honesty and scope.**` paragraph and the proof's consistency remark must
   be corrected in place (every cycle element except the cycle minimum has
   finite stopping time; the minima 1, 5, 17 have sigma = infinity; the
   infinite family {5 * 2^m : m >= 1} has sigma = 1). Either correction is an
   edit to reviewed bytes: the card's Standing paragraph must disclose it and
   say that this acceptance applies to the bytes at c4f6a0b77, with
   `git diff c4f6a0b77` on the folder showing only the disclosed edits. If
   the correction is not made in the filing change, Standing must state the
   false sentence and the Roadmap must carry the correction as an open item.
3. **Durable record.** File under
   `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/`
   the report, the reviewer's `independent_checks.py` and the four planted
   controls with their outputs captured at filing, the author evidence rerun
   lines, and this grade; identify reviewer and grader by role and model
   only; name the subject revision c4f6a0b77 and the paths above; quote the
   verdict in full. `grader_work/grader_checks.py` may be retained as the
   grader's spot check; it is not one of the review's legs.
4. **Non-blocking edits.** Findings 2-4 (write `T_b : Z_{>=1} -> Z_{>=1}`;
   separate "B(T_minus) is infinite" from "three disjoint cycles" in (c); add
   one N not divisible by 2^(k+j) to leg 4) are recommended. Any such edit is
   disclosed under Condition 2's mechanism.

## 6. Grade

**PASS.** The report meets the full contract, the reviewer's independence is
established by its disclosures and by the content test, and the verdict
**refutation-failed** is warranted: I re-derived Steps 1-4, (b) and (c)
myself, reran the author evidence in both modes, reproduced the reviewer's
checks and planted controls, and ran my own integer-route checks on tables
the reviewer did not use; nothing false was found in the statement field's
clauses (a), (b), (c) or its map convention. The one true finding (Finding 1)
lies in statement-adjacent scope text and a proof remark marked not needed;
it is handled by Condition 2. This PASS is the tier-1 acceptance of L33 at
revision c4f6a0b77 under the tier law.
