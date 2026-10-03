---
name: theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review/grade
title: Grade of the L379 refutation-charge whole-claim review (regrade)
desc: |
  Regrade of the L379 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1), distinct from author, reviewer
  and prior grader: contract and independence checks, part (e) re-applied
  under the live standing (L376 and L328 at tier 1 on filed records), the
  grader's own third-route checks and reruns of the author evidence and the
  reviewer's legs; grade PASS, the tier-1 acceptance of L379 in the order
  L328, L376, L379, with filing conditions.
tags: []
sources: []
created: 2026-09-18T06:10:00Z
updated: 2026-09-18T06:10:00Z
---

# Grade of the L379 refutation-charge whole-claim review (regrade)

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author, from the reviewer and from the prior grader; given
only this grading assignment; no messages sent or received; nothing
delegated; read and ran only inside the read-only checkout and the folders
holding the report and the reviewer's legs.

- Report graded:
  `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review/report.md`,
  with the reviewer's legs beside it at grading time (`indep.py`,
  `cf_exact.py`, `indep_fh.py`, `control0.py`..`control5.py`,
  `indep_run1_output.txt`).
- Prior grade: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review/grade_withheld.md`
  (WITHHELD on contract part (e) alone, at a time when both premises read
  tier 0; nothing found false). Its judgment is preserved as written; this
  grade re-applies part (e) under the live standing, as that grade's first
  condition anticipated, and is the judgment that authorizes the standing
  recorded below.
- Subject: L379 as of 2026-09-18T00:26:09Z, paths
  `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`
  (`statement:` field and card), `_proof.md` (sections 0-9),
  `break_ledger.md`, `evidence/_index.md`, `evidence/main.py`; premises at
  their `statement:` fields,
  `collatz/theory/g1_tower/L376_no_u1_return_pw/_index.md` and
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`; standing
  rows in `collatz/standing.md`. Read from the read-only checkout of the
  repository as it stood on 2026-09-18T05:42:56Z, which stayed clean before
  and after every run; frozen bytes read as the paths stood on
  2026-09-18T00:26:09Z.
- Change since the review, checked over
  `collatz/theory/g1_tower/L379_break_rewrite_dissolved/` between the trees
  as they stood on 2026-09-18T00:26:09Z and on 2026-09-18T05:42:56Z: one
  file, `_index.md`, 6 insertions and 5 deletions, all in the front
  matter's `updated:` stamp and the card body's "Current standing" paragraph
  (the sentence about the premises' standing now reads that L376 and L328
  are at tier 1 on filed records). The `statement:` field is byte-identical
  (a diff of the two front matters shows only the `updated:` line);
  `_proof.md`, `break_ledger.md`, `evidence/_index.md` and `evidence/main.py`
  are unchanged; `tools/`, `pyproject.toml` and `uv.lock` are unchanged. The
  statement, proof and evidence the report assessed are therefore the live
  text, and the report remains about its subject.

## Grade: PASS

**Tier: this PASS is the tier-1 acceptance of L379.** The review is a
refutation-charge whole-claim review under the full contract, its verdict is
**refutation-failed** (the opposite verdict, refuted-as-stated, was not
reached), the contract is met, the independence record qualifies, and part
(e) is met in the live ledger as of 2026-09-18T05:42:56Z: both consumed
premises, L376 and L328, stand at tier 1 with no `standing: stale` mark,
each on a graded review record filed under its own card, promoted in the
order L328 then L376. Under `wiki/verification.md` ("For tier 1, a PASS
grade on a refutation-charge whole-claim review whose verdict is
refutation-failed is that acceptance") the card records tier 1 citing this
grade and asserts none of its own. Tier 2 is not in reach: no Lean
declaration exists for L379.

Scope and inherited qualifications, to stay visible on the card: THEOREM U,
A-dagger, S-dagger, K-dagger with its census, L-dagger and R-dagger consume
nothing beyond elementary arithmetic. The fenced thresholds 80/662, C-dagger
and E2 consume L376's fenced measure (LEMMA PW, kappa = 57 on
1 <= q <= q_217 - 1); E1 and E3 consume L328's measure EIM(14.3, 360, 1),
whose tier 1 covers the derivation from Rhin's published Proposition (7) and
does not certify Rhin's proof (library read status "claims checked; proof
not verified"). E1 and E3 are exactly as strong as L328, as the report and
the proof's section 9 both say.

## Contract check

Every required part is present and identifiable in the report: a subject
block with the reviewer's role and model, independence facts, the frozen
revision (short and full), repository-relative paths read and an explicit
not-read list, the exact claim scope and convention (the whole `statement:`
field on T, plus lane 3x+1 with anchors x = 2^d m - 1, twin lane
parenthetical), and the independent code with rerun instructions; an
independence section; (a) a restatement I re-mapped sentence by sentence
against the frozen statement field (anchor and hop-boundary conventions, the
chain quantities, THEOREM U's identity, half-open window and
equality-iff-tight, A-dagger's three clauses, S-dagger's identity and each
consequence with the pinning hypothesis x_min >= W/ln 2, K-dagger with the
finite census and its range, L-dagger's exactly-one-odd-class conclusion,
R-dagger's one-sided budget, the fenced thresholds with their criterion and
fence, E1 "for every D, no fence", E2, E3, and the closing scope sentence),
with no quantifier widened, dropped or strengthened; (b) an item-by-item
verdict on all seven canonical modes, the Collatz-specific 2-adic item, all
twelve named patterns (one PARTIAL FAILURE filed as Findings 1 and 2) and
the two neighboring disciplines; (c) three weakest steps re-derived in the
reviewer's words; (d) the strongest attack, a structurally different
counterexample search on the two finite sentences plus an exact certificate
of the consumed fenced measure; (e) the dependency reading used, per
consumed sentence, with the reading's revision named; fifteen numbered
attacks; seven numbered findings with severity and load-bearing status; the
verdict spelled in full; limitations; independence facts. The reviewer
asserts no tier and did not grade.

I derived the consumed-row list from the frozen bytes myself: the statement
field and `_proof.md` name L376 and L328 only (`depends_on: [L376, L328]`
agrees); `evidence/_index.md` and `evidence/main.py` name no other claim;
`break_ledger.md` names L376, L378, L544, L546, L116 and L93 only inside its
history, fold-record and "naming edges, not inputs" prose, and no statement
sentence is proved there (`_proof.md` is self-contained given the two cited
inequalities). The report's list is complete; no assignment defect.

One record defect, not a contract void, already noted by the prior grade and
still present: `indep_run1_output.txt` predates the final `indep.py`
(its line 29 reads `FAIL (f) g(84/53) == 1/186 ...` and it ends
`[exited with code 144]`). The final `indep.py`, rerun here from a copy,
prints `FAILS: []` and exits 0 with the (f) line passing. Condition 3 below.

## Independence check

The reviewer discloses fresh context, no prior work on L379 or its
predecessors, no messages, no delegation, an allowed set of the frozen
subject, the two premise statement fields, the three standing rows and the
two law pages, and one exposure: the whole L379 card was printed, so its
Significance, Doors, Current standing and Roadmap prose entered context.
Ruling: **not a contamination.** The card is the claim's own committed page
and part of the exact subject; its standing prose is what the checklist item
"verifier quotations are claims" obliges a reviewer to read; the exposed
text recounts earlier unretained passes and records that no report or grade
is retained, and carries no mathematics beyond the statement, no attack and
no verdict detail. The report's content bears out independence: Finding 1
(L376's statement field does not state the consumed inequality) follows
from the L376 statement field alone; Finding 3 (the proof's "W/187" remark
is wrong) contradicts the frozen proof; the uncapped census, the exact
continued-fraction certificate and the five planted-defect controls are the
reviewer's own work. Nothing in the report could only have come from
excluded material. For future assignments, extract the statement field by a
targeted command so this exposure does not recur; that is hygiene, not a
defect here.

The reviewer is not the author; I am distinct from the author, from the
reviewer and from the prior grader; each of the two graders is identified by
role and model only, with distinct judgments preserved (the prior grade's
WITHHELD at tier-0 standing, this grade's PASS at tier-1 standing).

## Mathematical check (not taken on trust)

I re-derived the two most load-bearing steps by hand and recomputed them by
routes distinct from the author's evidence (closed-form hops,
`log2_enclosure(3, 800)`, ln 2 by the series sum 1/(k 2^k)) and from the
reviewer's legs (x-coordinate raw-map simulation, exact atanh series). My
script `grader_check.py` beside this grade (standard library only; hops
simulated step by step in u = x + 1 coordinates, ln 2 and log2 3 enclosed
from the `decimal` module's correctly rounded `ln()` at 60, 420 and 480
digits and widened into exact Fractions; every load-bearing comparison
exact) prints 32 `[ok]` lines and `GRADER REGRADE CHECK: ALL PASS`, exit 0,
in about 1 s; its output is `grader_check_output.txt`.

1. **THEOREM U (the base of every dagger).** In u = x + 1 coordinates an
   odd T-step is u -> 3u/2 and an even step is u -> (u + 1)/2, so from the
   anchor u = 2^d m the d odd steps reach 3^d m and the v halvings reach
   u' = (3^d m + 2^v - 1)/2^v = 2^{d'} m', which is the identity
   m' 2^{d'+v} = 3^d m + (2^v - 1); v = v_2(3^d m - 1) because the halvings
   stop at the first even u'. Window: with t = f - 1 = (2^v - 1)/(3^d m) and
   3^d m = 2^v x' + 1, t >= 1/(2x'+1) iff (2^v - 2)(x' + 1) >= 0, equality
   iff v = 1; t < 1/x' iff -x' < 1. Twin lane: u = x - 1, halving
   u -> (u - 1)/2, identity with the carry negated, window
   1 - 1/x' < f <= 1 - 1/(2x' - 1) needing x' > 1 (Finding 5's pole).
   Checked by the step-by-step simulation on the grid d < 25, odd m < 400
   and on 400 random (d, m) with d up to 160 and m up to 2^140, both lanes:
   identity, exact valuations, window and equality case hold in every case;
   the twin pole hits below 2000 begin 3, 11, 29, 43, 171, 683 as the
   report says.
2. **The Diophantine/Archimedean pinch (C-dagger/C1-dagger, E2, E1, E3).**
   On a return 2^A = 3^D P with P > 1, so 0 < A - D L3 = log2 P. Upper
   side: log2 f_i = ln f_i / ln 2 < (f_i - 1)/ln 2 < 1/(x_{i+1} ln 2) by the
   window, so log2 P < W/(x_min ln 2), and under a depth floor delta on all
   anchors x_i >= 2^delta - 1 and W <= D/delta, giving
   log2 P < D/(delta (2^delta - 1) ln 2). Lower side: A/D = p/q in lowest
   terms has q | D, so q <= D. Fenced (q <= D <= Q <= 10^100 < q_217):
   A - D L3 = D |L3 - p/q| > D/(57 q^2) >= 1/(57 D), so a return needs
   delta (2^delta - 1) ln 2 < 57 D^2 <= 57 Q^2, and the kill criterion is
   (2^d - 1) d ln 2 >= 57 Q^2. Unfenced (L328): > D/(360 q^{14.3})
   >= 1/(360 D^{13.3}); with delta >= (143/10) log2 D + 9,
   2^delta >= 512 D^{14.3}, 2^delta - 1 >= 511 D^{14.3} (as D^{14.3} >= 1),
   delta >= 9, so delta (2^delta - 1) ln 2 >= 9 * 511 * ln 2 * D^{14.3}
   > 360 D^{14.3}, whence log2 P < 1/(360 D^{13.3}) < log2 P. E3 replaces
   the anchor floor by the tight-hop mantissa floor 3^{d_min} and uses
   6 * 729 * ln 2 > 360. Computed exactly with my ln 2 enclosure: 80, 120,
   199, 331, 662 pass and 79, 119, 198, 330, 661 fail their fences (margins
   1.176 at 10^12 and 1.541 at 10^100); the tight 51/418 likewise;
   9 * 511 * ln 2 > 360 and 6 * 729 * ln 2 > 3000; the E1 kill inequality
   and the chain step (2^delta - 1)^10 >= 511^10 D^143 hold at the minimal
   hypothesis depth on twelve grid points including the off-grid 7^20 and
   2 * 10^6 + 1 (10th-power exact); D = 1 gives delta = 9.
3. **The consumed fenced measure (the clause Finding 1 concerns).** Own
   continued fraction of log2 3 from the `decimal` enclosure at 420 digits,
   common prefix of both enclosure ends to a_397 (identical at 480 digits):
   a_0..a_14 = 1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55; q_13 = 190537,
   p_13 = 301994; max{a_1..a_217} = 55 exactly at indices 14 and 46;
   a_218 = 100; q_217 has 107 digits and exceeds 10^100; every
   c_k = 1/(q_k |q_k L3 - p_k|) < 57 for k <= 216 and c_13 in
   (56.39, 56.40), so kappa = 57 holds on 1 <= q <= q_217 - 1 and 56 fails
   at q_13 (LEMMA PW: kappa = 2 + max a_j = 57); direct sweep
   57 q |q L3 - p| > 1 for all q <= 10^6. This agrees with the reviewer's
   exact certificate, with L376's `_proof.md` section 1 and with the L376
   record.
4. **K-dagger census.** Own uncapped census in u-coordinates over all
   x_0 = 3 (mod 4) below 2 * 10^6, return test before the depth test,
   terminal depth free: exactly {3, 23, 39, 5631} with (W, D, X, spike) =
   (1, 2, 2, -1), (1, 3, 3, -2), (2, 5, 2, -1), (8, 29, 14, -5); the longest
   all-deep run from any start in range is 17 hops, so the author's 200-hop
   cap hid nothing (Finding 4 is a hazard, not a defect); every witness pays
   (d_W - d_0) + X > D(L3 - 3/2) against the upper end of my L3 enclosure,
   and W <= D/2 holds on each.
5. **S-dagger ledger, pinning and Finding 3.** W <= (D + n_1)/2 and
   W + X > D(L3 - 1) give n_1 + 2X > (2 L3 - 3) D; 3^50 > 2^79 gives
   L3 > 79/50 and 2 * 79/50 - 3 = 4/25 exactly, so 2 L3 - 3 > 4/25 strictly;
   3^12 > 2^19 gives 1/(L3 - 1) < 12/7. Pinning: log2 P < W/(x_min ln 2)
   <= 1 puts the integer W + X in the open unit interval above the
   irrational D(L3 - 1), so W + X = ceil(D(L3 - 1)). Finding 3:
   g(L) = (12L - 19)/(6L - 6) has g(84/53) = 1/186 exactly and is
   increasing, so 3^53 > 2^84 alone gives n_1 > W/186; 3528/2226 = 84/53, so
   the evidence's "via 3^2226 > 2^3528" adds nothing; 1/g(L3) lies in
   (179.4, 179.6); the proof's "W/187" remark is wrong as the report says.
   Trivial cycle: A = 2, P = 4/3 = 1 + 1/(2 * 1 + 1), the tight equality
   case.
6. **L-dagger.** Backward, each division by 3^{d_i} is one congruence on
   the next mantissa's class; m_i = (even - odd)/odd is automatically odd
   when integral; positivity from m_{i+1} >= 1. Brute force over all odd
   m_W in [1, 2 * 3^D] for 25 random words: exactly one class each, and the
   forward u-map run from the realized m_0 has the exact word and terminal
   depth.
7. **Reruns.** `evidence/main.py` from the frozen bytes (copied out of the
   tree as it stood on 2026-09-18T00:26:09Z, run with the checkout's
   `.venv` Python 3.12 and the checkout's unchanged `tools`): full mode
   17/17 checks, exit 0, 1.13 s; `--quick` 17/17, exit 0; the evidence
   index's rerun line and the card's "(exit 0)" hold. The reviewer's final
   `indep.py` (`FAILS: []`, exit 0), `cf_exact.py` (kappa = 57 exact on the
   fence, 56 fails at q_13, exit 0) and `indep_fh.py` (exit 0) rerun clean
   from copies.

Every displayed identity, inequality, constant and finite list I checked
holds. The reviewer's Findings 1-7 are accurate; none is a counterexample or
an unproved load-bearing step. The verdict refutation-failed is warranted.

## Part (e): dependency standing

| id | frozen `standing.md` as of 2026-09-18T00:26:09Z | live `standing.md` as of 2026-09-18T05:42:56Z | stale | load-bearing for |
| --- | --- | --- | --- | --- |
| L376 | proved, tier 0 | proved, tier 1 | no | fenced thresholds 80/662, C-dagger, C1-dagger, E2 |
| L328 | proved, tier 0 | proved, tier 1 | no | E1, E3 (and L376's own clause (b)) |
| L379 | proved, tier 0 | proved, tier 0 | no | (the subject) |

The reviewer recorded the frozen reading, which was also live at review
time, and the prior grade applied it: (e) failed then. The applicable
reading at this filing is the live one. Both rows carry tier 1 on filed,
graded refutation-charge records as of 2026-09-18T00:26:09Z
(`L328_rhin87_effective_measure/evidence/verify/refutation_review/`,
PASS with tier 1 asserted;
`L376_no_u1_return_pw/evidence/verify/refutation_review/`, PASS as
the acceptance once L328 stood at tier 1, promoted in the order L328 then
L376 and recorded on both cards). Both premise statement fields are
byte-identical between the two revisions. The only `stale` marks in the live
table are on L302 and L303, unrelated. The order is acyclic: L328, then
L376, now L379.

**Finding 1 resolved.** The L379 proof's section 0 cites L376 for
|L3 - p/q| > 1/(57 q^2) on 1 <= q <= q_217 - 1, a clause L376's statement
field does not state (it states THEOREM NO-U1-RETURN-PW and "kappa = 57 is
integer-optimal below the fence"). The clause is not owed or unsupported: it
is stated and proved as LEMMA PW in L376's `_proof.md` section 1, which the
L376 record re-derived (reviewer and grader both) as part of that claim's
tier-1 review; the L379 reviewer proved it independently by an exact
continued-fraction certificate (`cf_exact.py`, rerun here); and I confirmed
it by a third route above. The defect is citation precision (the proof
cites the claim page for a clause its proof, not its statement, asserts),
disclosed by the report and carried here as conditions 2 and 5. It does not
defeat the composition and does not block the acceptance.

## Conditions

1. **Acceptance in force at filing.** L379 records tier 1 citing this grade
   and the report, in the order L328, L376, L379, recorded on all three
   cards; the card asserts no tier of its own and names reviewer, prior
   grader and this grader by role and model only. Should L376 or L328 be
   refuted or return to open, L379 becomes stale under the standing rules;
   if either later falls to tier 0 only for want of a retained record, this
   acceptance stays in force and the card discloses the premise's live
   standing.
2. **Filing.** File the report, the reviewer's `indep.py`, `cf_exact.py`,
   `indep_fh.py` and the five planted-defect controls (or the recipe for
   them), the prior grade, this grade and `grader_check.py` with its output
   under `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/`,
   with rerun instructions; identify the subject by date
   (2026-09-18T00:26:09Z) and paths only, no byte hashes, no seat, session
   or harness names. The filed `cf_exact.py` is the record's own proof of
   the consumed fenced-measure clause (Finding 1); keep it runnable.
3. **Regenerate the captured output.** Do not file `indep_run1_output.txt`
   as it stands (stale FAIL line, exit 144); file the output of the final
   `indep.py` (my rerun's `indep_output.txt`, `FAILS: []`,
   exit 0, or a fresh one).
4. **Disclosures on the card.** The standing line says the reviewed text is
   the current text of the statement field, `_proof.md`, `break_ledger.md`
   and the evidence, the card body alone having changed since
   2026-09-18T00:26:09Z; it names L376's LEMMA PW (`_proof.md` section 1)
   as the consumed fenced clause and says E1/E3 inherit L328's tier-1 scope
   (Rhin's Proposition consumed as published; Rhin's proof not certified).
5. **Citation repair, later and disclosed.** Repointing `_proof.md` section
   0 at L376's LEMMA PW (or exposing the inequality on L376's statement
   surface) is a citation repair that changes no mathematics; if made, the
   standing line must then say the current proof text differs from the
   reviewed text only there. Do not fold it into the filing that promotes.
6. **Non-blocking author repairs** for the integrator to reconcile: Finding
   3 (proof section 3(d) "W/187" should read W/186; evidence check 4's "via
   3^2226 > 2^3528" overstates), Finding 4 (assert the census cap was never
   reached), Finding 5 (exclude the twin pole x' = 1 on the statement
   surface), Finding 6 (W >= 1 for C > 0), Finding 7 (E1a leg is
   decoration). None affects the verdict; each edit to a reviewed byte is
   disclosed on the standing line per `wiki/verification.md`.
7. **Prior-grade note, bearing on nothing.** The prior grade's remark that
   the author used an atanh series is inaccurate: the frozen `main.py` uses
   sum 1/(k 2^k) for ln 2 (line 98); the reviewer used 2 atanh(1/3). No
   conclusion depends on it.

## Grader's read set and files

Read: the report and the reviewer's legs beside it; the prior grade;
`wiki/verification.md` (Independence and the assignment; Exact subjects;
Report contract; Independent routes; Grading and claim standing; Audit
checklist; Collatz-specific) and `wiki/anatomy.md` "Tiers"; the frozen L379
pages and evidence listed under Subject; the L376 and L328 statement fields
at both revisions and their live card standing prose; L376's `_proof.md`
section 1 (LEMMA PW) and its diff since 2026-09-18T00:26:09Z (one list of
partial quotients completed with a_267 = 75; ladder constants unchanged);
the filed L376 and L328 records (`_index.md` and `grade.md` of each
`refutation_review/` folder); `collatz/standing.md` header and the
L328, L376, L379 rows at both revisions and the two stale rows; the L328,
L376 and L379 rows of `collatz/lemmas.md` as of 2026-09-18T05:42:56Z.
Executed: `evidence/main.py` (frozen bytes, both modes), the reviewer's
three legs (copies), and `grader_check.py`. Not read: research pages, door
pages, other claims' reviews or grades beyond the two premise records, the
`tools` source, the report's control copies beyond their listing.

Files beside this grade at grading time: `grader_check.py`,
`grader_check_output.txt`, `evidence_full_output.txt`,
`evidence_quick_output.txt`, `indep_output.txt`, `cf_exact_output.txt`,
`indep_fh_output.txt`, and `frozen/` (the subject folder extracted from
the tree as it stood on 2026-09-18T00:26:09Z).
