---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_609646933/grade
title: Grade of the L115 refutation-charge whole-claim review (repaired statement)
desc: |
  Grade of the second L115 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks
  (the reviewer's exposure to the card's Standing prose ruled
  non-contaminating), exact re-derivations, reruns of the author evidence
  and the reviewer legs, the mathematical verdict confirmed; grade WITHHELD
  on part (e) alone (L47, L497 and L498 read tier 0), no tier asserted, with
  statement-surface repairs required before any tier.
tags: []
sources: []
created: 2026-09-18T03:45:00Z
updated: 2026-09-18T03:45:00Z
---

# Grade of the L115 refutation-charge whole-claim review (repaired statement)

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing, received nothing, no web access.
- **Report graded:**
  `collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_609646933/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed** with contract part (e) reported unsatisfied).
- **Subject:** L115 (bounded-excess fragments) frozen at revision `609646933`
  (`6096469339748d5a4bae81663bde29cdd4dd3b2b`), read from a read-only
  worktree of that revision; paths
  `collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`
  (statement lines 15-94, conventions 142-160, frontmatter `depends_on`),
  `.../_proof.md`, `.../evidence/_index.md`, `.../evidence/main.py`,
  `.../evidence/util/fragments.py`; premise statement fields of L497, L498 and
  L47; `collatz/standing.md` rows for L47, L115, L497, L498. The checkout was
  clean before and after grading; nothing under it or under the main checkout
  was edited. Grading date 2026-09-18 (UTC).
- **Grade: WITHHELD.** No tier asserted; L115 remains author-recorded, tier 0.
- **Law read first:** `wiki/verification.md` (Independence and the assignment;
  Report contract; Grading and claim standing; Audit checklist; Collatz-specific)
  and `wiki/anatomy.md` section Tiers.

## 1. Contract check — every required part is present

| Part | Present | Where |
| --- | --- | --- |
| Subject block: role, independence facts, frozen revision, paths, claim scope and convention, code location and rerun instructions | yes | "Subject" (revision, paths with line ranges, convention paragraph read, legs A-C reproduced in Appendices A-C with rerun lines) |
| Independence section: separation, allowed set read, subject unchanged, excluded communication or search exposure | yes | "Independence" (two disclosures, see section 2) |
| (a) Restatement preserving quantifiers, scope, convention | yes | "(a) Restatement" |
| (b) Item-by-item checklist verdicts, canonical modes and named patterns, Collatz-specific 2-adic item, inapplicable modes marked | yes | "(b) Checklist verdicts" — all seven canonical modes, the 2-adic item, and all eleven named patterns carry a verdict; the two neighboring disciplines are addressed |
| (c) Weakest steps re-derived (up to three) | yes | three steps |
| (d) Strongest attack and why it failed | yes | repaired range and boundary of (ii); (iii) crossing |
| (e) Dependencies with the reading used | yes | `standing.md` at 609646933; L497, L498, L47 each `proved / 0`, no stale mark |
| Attacks (serious, named, with outcomes) | yes | 17 attacks including planted controls |
| Numbered findings with severity and load-bearing status | yes | Findings 1-6 |
| Verdict spelled in full | yes | **refutation-failed** |
| Limitations | yes | six items |

No part is missing, so the report is not void on form. Verdict words are
written in full throughout.

## 2. Independence check

Facts disclosed by the report: fresh-context session, not the author of
L115, its repair, its evidence or its premises; read exactly the paths in its
subject block; frozen commit resolves and the checkout stayed clean; no
messages sent or received, no delegation, no web access; `evidence/verify/`
(including the retained prior record `refutation_review_a9fa24a6a/`), research
pages and other reviews or grades were not opened; no broad tree search.

Two disclosures for the grader to resolve:

1. **Read-set overshoot onto the card's Standing and Roadmap prose** (card
   lines 181-296), read because `_index.md` was `cat`-ed as one file, plus
   the one-sentence `verify/` link line in `evidence/_index.md`. **Ruling:
   non-contaminating.** Reasons: (a) the text is committed content of the
   frozen subject page itself, not the author's private plans, memory or
   advocacy supplied to the reviewer, and not the retained prior report; the
   contract's exclusion list targets private material, sibling verdicts and
   unrelated approach information; (b) the prior-cycle content it carries (the
   clause (ii) witness num/den = 3, k = 1) was, by the report's account,
   already in the assignment, which is the explicit prior-cycle exception;
   (c) content test: nothing in the report could only have come from that
   prose — none of its numbers (ledger to k = 1500, balanced ray to
   j = 200 000, the L = 1024 probe) appears anywhere in the attacks, legs or
   findings, whose horizons (k <= 14/12, 300, 3000; 120 000 and 50 000
   levels; k <= 4000; the non-ladder rationals 181/104 and 325/186) are the
   reviewer's own; Finding 4 (part (iii) reads as unconditional) follows from
   the statement's "Inputs:" line and the standing rows, which part (e)
   obliges the reviewer to read anyway; Findings 1, 2, 3, 5 and 6 have no
   counterpart in the prose; (d) the report's outcome runs against the
   author's interest on standing ((e) failed, five defects filed), showing no
   steering toward agreement. The reviewer disclosed the exposure in the
   report itself. A later grader who reads the exclusion more strictly would
   need a fresh reviewer; this grade records the ruling so that need not be
   re-litigated on a re-read.
2. **Assignment defect: L47(iii) omitted from the premise list.** The proof's
   class-level readings of (i) and (iv) consume the Terras encoding bridge
   ("the encoding bridge of the survival cocycle, instance-verified in the
   evidence"), and the statement links L47 for its objects, but L47 is
   neither in the assignment's premise list nor in the card's `depends_on`
   (`[L497, L498]`). **Resolution:** L47 is a consumed row for the
   class-level clauses; it stands at tier 0 in the live ledger, so it joins
   the (e) failure below. The reviewer disclosed the omission, read only
   L47's statement field, and re-derived the bijection independently
   (Attack 3), so the report's mathematics does not depend on L47's own
   assertions. The defect does not void the report; the card should add L47
   to `depends_on` or the proof should carry the two-line bijection argument.

The reviewer's reading of L47's statement field, beyond the assignment's
premise list, is proper: the contract requires the consumed list to be derived
from the frozen bytes, not from the author's summary.

## 3. Mathematical core — what this grader checked

Nothing below was taken on trust from the report.

**Evidence program rerun** (claim directory, checkout `.venv` Python 3.12.13,
`PYTHONDONTWRITEBYTECODE=1`): `python3 evidence/main.py --quick` -> `ALL
CHECKS PASS (20 checks)`, exit 0, 0.12 s; `python3 evidence/main.py` -> `ALL
CHECKS PASS (37 checks)`, exit 0, 1.78 s. `Checker.finish` returns 0 iff no
check failed, as the report says. Worktree clean afterwards.

**Reviewer legs rerun from the appendix text** (extracted from the report, not
from the reviewer's scratch; the extracted files are byte-identical to the
reviewer's scratch copies): leg A (`indep_small.py`) 26 checks pass, exit 0,
39 s; leg B (`indep_windows.py`, with `L115_EVIDENCE` set to the frozen
evidence folder) 25 checks pass, exit 0, 24 s — 513 and 257 distinct
length-L factors, factor set equal to the evidence's interval blocks, all
sixteen cells passing and ladder-extreme, mincol_12 10^512 > 19^512 and
mincol_8 10^512 > 19^512 false, the m = 5, E = 32 upper 2/1 vacuous; leg C
(`indep_bounds.py`) 25 checks pass, exit 0, 171 s — both (ii) conclusions
exact for all k <= 4000 in all sixteen cells, P(18409) true and P(18408)
false in two integer forms, the L498 constant, the share bases.

**Own re-derivations (exact arithmetic, own code, third primitives where
possible):**

1. *Repaired upper chaining of (ii)* — the step where the pre-repair statement
   fell. With k - 1 = tL + r, S_E(k) <= maxcol^t S_E(1 + r) <= q^(tL) 2^r
   (q = num/den, maxcol < q^L, doubling from S_E(1) = 1). The stated bound
   (2/q)^L q^k follows iff 2^r q^(-1-r) <= (2/q)^L, i.e.
   (1/2)(2/q)^(r+1) <= (2/q)^L, which holds for all 0 <= r < L exactly when
   2/q >= 1, i.e. num/den <= 2 — the repaired hypothesis — with a spare
   factor 2. Checked exactly over every certified rational, q = 2 and
   q = 1001/1000 for L in {1, 2, 5, 17, 64}; the same algebra fails for q = 3
   at r = 0, L = 512 (the old witness). Lower direction: tL = k - 1 - r >= k - L,
   so mincol^t > q^(tL) >= q^(k-L); for t = 0 the balanced ray gives
   S_E(k) >= 1 >= q^(k-L). Index bookkeeping checked for L in {3, 5, 512}.
2. *Share constant of (iii)*. With Shed_E(j) <= S_E(j-1) <= (2den/num)^512
   (num/den)^(j-1) and g_(j-1)(0) >= (c/2) u^J 2^j / J, the quotient is
   (2den/num)^512 J (num/(2den))^(j-1) / (c u^J) <= (2den/num)^512 (19/10)^512 J
   (10 num/(19 den))^J using j - 1 >= J and num/(2den) < 1. Verified as an
   exact Fraction inequality for the four certified uppers, J in {3, 7, 20},
   every j in (J, 2J]; base 10 num < 19 den for all four. Pigeonhole:
   c u^J - vhat^(2J) >= (c/2) u^J is exactly P(J); at most J jump levels in
   (J, 2J].
3. *Crossing and inputs*: P(18409) true, P(18408) false by the Fraction form
   and by a third integer form (19^J 10^512 250000^J vs
   2 * 20^J 19^512 233289^J); monotonicity driver 4750000 > 4665780;
   65^65 1000^65 < 1932^65 24^24 41^41 and 1932/2000 = 483/500, so L498(b)
   with its isolating interval yields N_3(k)/2^k < (483/500)^k as the proof
   uses. Only what L497(iii) and L498(b) state is consumed.
4. *Telescoped death ledger*: N(j) = 2N(j-1) - [jump] g_(j-1)(0) and
   1/2 + sum of jump terms + N(k)/2^k = 1 exactly to k = 200 for both m, by
   an own dictionary-based untruncated cocycle.
5. *One certificate cell by a third primitive*: for m = 3, E = 2, L = 512 the
   column sums of five windows of the actual driving word computed by explicit
   3x3 matrix products agree with packed forward propagation, and each lies
   strictly inside ((5/3)^512, (7/4)^512); with an own truncation both (ii)
   conclusions hold for that cell for all k <= 1500; S_0(k) = 1 for k <= 1500;
   3^12 > 2^19 and 5^7 > 2^16.

**Findings, as assessed by the grader.** Finding 1 (the parenthetical
"largest passing lower, smallest passing upper" has no named domain; over all
rationals no largest exists and 181/104, 325/186 pass at E = 2): confirmed by
leg B; I accept the reviewer's classification as an ill-defined statement
surface rather than a disproof, because the intended ladder-relative reading is
stated in the proof and in the card's "How to verify", and no reading over all
rationals can be satisfied by any lower certificate; a stricter reader would
call the literal reading false. Either way the sentence must be repaired
before this statement carries a tier. Finding 2 (`g_(j-1)(0)` in (iii) means
the untruncated cocycle's vector): confirmed from the statement text; a
wording defect. Finding 3 (L47 consumed, undisclosed): confirmed; resolved
above. Finding 4 ((iii) presented as an unconditional THEOREM clause while
resting on tier-0 inputs; the same holds for (ii)'s block superset L497(i) and
the class-level readings via L47(iii)): confirmed; this is the (e) failure
below. Finding 5 (the evidence tests hypotheses, not (ii)'s conclusions; quick
mode skips the window certificates): consistent with `main.py`'s docstring and
the two transcripts; a coverage note, and leg C is a suitable conclusion test
to adopt. Finding 6 (share bound above 1 at J1 for E in {4, 5, 6}): reproduced
(log bounds -1107.1, 47.9, 259.7, 350.0); informational, the statement claims
only the limit.

The reviewer's verdict **refutation-failed** on the mathematics of the frozen
statement is warranted by what I checked: no clause of (i)-(v) is false as a
mathematical assertion given its named inputs, the repaired range of (ii) is
exactly what the argument needs, and all sixteen cells and the crossing
J1 = 18409 stand.

## 4. Dependency reading at grading

`collatz/standing.md` at 609646933, and the live ledger at the main
checkout's HEAD `cf5c9132f` (two commits later), both read: L47 `proved | 0`,
L497 `proved | 0`, L498 `proved | 0`, L115 `proved | 0`; no `stale` mark on any
row. `git diff 609646933 cf5c9132f` on the L115 card folder and the three
premise cards is empty, so the reviewed bytes are the live bytes.

Load-bearing consumption, from the frozen proof: (ii) consumes L497(i) (the
L+1 interval blocks as an exact superset of all length-L windows); (iii)
consumes L497(iii) (N_3(k) >= (19/10)^(k-512)) and L498(b) with its isolating
interval (N_3(k)^65 <= R^k, r3 < 1932/1000); the class-level readings of (i)
and (iv) consume L47(iii) (the Terras bijection). Every one is tier 0. Under
the contract, "a tier-0 load-bearing citation fails the audit", and the frozen
statement does not present these conclusions as explicitly conditional (the
THEOREM label covers all parts; (iii) names its inputs as facts; (ii) states the
superset as fact; (i) calls the bijection "instance-verified"). The
unconditional word-level content of (i), the witnesses of (iv) at word level,
and (v) consume no premise, but they are not separable clauses of the frozen
statement for tier purposes.

## 5. Grade and tier

**Grade: WITHHELD.** The report meets every part of the contract, its
independence stands under the rulings in section 2, and its mathematical
verdict is confirmed, so nothing is false and the report is not void. What is
unmet is contract part (e): every premise on which the proof's validity rests
(L497, L498, L47) is author-recorded at tier 0 in the live ledger, and the
frozen statement presents the dependent conclusions unconditionally. That bars
a tier-1 acceptance; a PASS here would read as the tier-1 acceptance under the
law for refutation-charge reviews, which the record cannot warrant.

**Tier asserted: none.** L115 stays at tier 0 (author-recorded). This grade is
not a tier-1 acceptance. The card may record this review (verdict
refutation-failed on the mathematics; (e) unsatisfied) and this grade
(WITHHELD, no tier) by role, citing the frozen revision 609646933 and the
report path once the record is filed under `evidence/verify/`.

## 6. Conditions

1. **To convert this grade to acceptance on the same frozen bytes:** L497
   (clauses (i) and (iii)), L498 (clause (b) and its isolating interval) and
   L47 (clause (iii)) reach tier >= 1 with no stale mark in the live ledger
   while the L115 card, proof and evidence remain byte-identical to
   609646933 (`git diff 609646933 HEAD -- <the paths above>` empty). A grader
   then re-reads part (e) against this same report; no new review is needed
   for (e) alone. Condition 2 still applies before any tier is recorded.
2. **Statement-surface repairs required before any tier on this statement**
   (each is a statement edit and therefore creates a new frozen statement):
   name the threshold ladder in the (ii) parenthetical or drop the extremality
   descriptor (Finding 1); say in (iii) that `g_(j-1)(0)` is the untruncated
   cocycle's excess-0 entry (Finding 2); add L47 to `depends_on` or carry the
   bijection proof in `_proof.md` (Finding 3). Because these edits refreeze
   the statement, the realistic path to tier 1 is a single repaired card that
   also restates (ii), (iii) and the class-level readings as explicitly
   conditional on L497(i), L497(iii), L498(b) and L47(iii) (Finding 4),
   followed by one fresh refutation-charge review of that card; a review of a
   card made explicitly conditional can satisfy (e) for the implications
   while the antecedents stay tier 0.
3. **Evidence coverage, recommended:** adopt a conclusion test for (ii) (leg C
   is one, exact to k = 4000) so the certificate legs cannot stay green under a
   future chaining error; note on the card that `--quick` does not recompute
   the window certificates (it already does, in substance).
4. **Record hygiene:** when filing, keep the report's Appendices A-C as the
   runnable independent legs with their rerun lines, identify reviewer and
   grader by role and model only, and write the verdict words in full.
