---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review/grade
title: 'Grade of the L521 refutation-charge whole-claim review'
desc: |
  Grade of the L521 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session (Claude
  Fable 5.1): contract and independence checks with the content test,
  extraction fidelity against the frozen revision, the [d1] witness
  re-derived by hand and by the grader's own program with a second witness,
  reruns of the author evidence, the reviewer's code and the planted
  controls; grade PASS, verdict refuted-as-stated on [d1] accepted, no tier
  asserted.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# Grade of the L521 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Not the
author, not the reviewer; given only this grading assignment.

- **Report graded:** `report.md` in this folder (at grading time in the
  reviewer's scratch folder outside the repository).
- **Subject:** L521 (the lock pinch) frozen on 2026-09-18T14:25:53Z, read
  from a read-only review worktree of the repository as it stood on that
  date. Paths: `collatz/theory/g1_tower/L521_lock_pinch_package/_index.md`
  (statement field), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; premises
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` and
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md` (statement
  fields); `collatz/standing.md` rows for L29 and L63.
- **Review type:** refutation-charge whole-claim review (not a fidelity
  audit; L521 has no Lean declaration).
- **Reviewer's verdict:** refuted-as-stated, on clause [d1] exactly.

## Grade: PASS

The report meets the contract in every part, its independence record is
clean, and its verdict is warranted by what I checked myself. The frozen
statement's clause [d1] is false as written, with a rerunnable exact-integer
witness that I reproduced independently.

## Tier: none asserted (declined)

A refuted-as-stated verdict warrants no tier. This PASS is not a tier-1
acceptance. L521 stays at the standing its record warrants: the frozen
statement as of 2026-09-18T14:25:53Z is refuted-as-stated on [d1]; every
other clause survived the commissioned attacks. See the conditions at the
end.

## 1. Contract check

Every required part is present under an identifiable heading:

| part | present | note |
|---|---|---|
| subject block: reviewer role and independence facts | yes | role and model only; no person, seat or session |
| subject block: frozen revision and repository-relative paths | yes | full and short commit; paths as the files name themselves; card path inferred from the proof page's front matter and confirmed by me to exist |
| subject block: exact claim scope and convention | yes | whole statement field, clause by clause, plus the map bracket |
| subject block: independent reasoning, code location, rerun instructions | yes | `work/attacks.py`, `work/route2_shift.py`, three mutants, rerun lines given |
| (a) restatement | yes | quantifiers, divergence hypothesis, anchored-window quantifier, both routes, necessity witness, the NOT-claimed paragraph all preserved |
| (b) checklist verdicts | yes | all 7 canonical modes, all 12 named patterns, the Collatz-specific 2-adic item, and the two neighbouring disciplines, each with an explicit verdict |
| (c) weakest steps | yes | three re-derived: the C-to-T transfer of L29(i)/L63(ii), the (d) drop bound, the (e) ceiling |
| (d) strongest attack | yes | defect exhibited with exact witness |
| (e) dependencies | yes | L29(i), L63(ii); standing reading stated (frozen rows), grader asked to confirm live rows |
| numbered findings | yes | 11, each with severity and load-bearing status |
| dependency standing read | yes | separate section |
| verdict | yes | spelled in full |
| limitations | yes | |
| independence facts | yes | separate section |

The report also names the author's evidence rerun line verbatim with both
modes' results, as the reproducibility-notes pattern requires.

## 2. Independence check

- The report discloses its read set exactly: the seven extraction files,
  `wiki/verification.md` (whole), `wiki/anatomy.md` "Tiers", and
  `tools/__init__.py` plus `tools/core/harness.py` (the `Checker` and
  `evidence_parser` that `evidence/main.py` imports; the evidence cannot be
  rerun without the package, so it is a required input of the subject, not
  excluded material). It states that the card body, other cards, research
  pages, `evidence/verify/`, other reviews and grades were not opened and no
  tree search was run.
- Content test: nothing in the report could only have come from excluded
  material. Every finding traces to the extraction files or the reviewer's
  own computation. The report contains nothing from the card's Standing,
  History or Roadmap text (for example it does not mention the card's own
  account of an earlier draft's refutation, which lives in the standing prose
  the reviewer did not read). Its verifier-quotations item is correctly
  marked outside the reviewer's subject.
- No delegation, no messages received or sent, no exposure disclosed; the
  only external text was the commissioning assignment.
- Frozen subject unchanged: I confirmed the worktree held the repository as
  it stood on 2026-09-18T14:25:53Z, the extraction's `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` are byte-identical to the
  worktree files, and the extraction's statement text equals the card's
  `statement:` field line for line (74 lines).
- The grader is distinct from author and reviewer and was given only this
  assignment.

Independence: met.

## 3. Mathematical check (not taken on trust)

**The witness for [d1], re-derived by hand and by my own code**
(`grader_check.py` beside this file, written without reading the reviewer's
code first). The frozen [d1] reads: "At a fixed anchor s*, every pd time
k > s* satisfies the floor -- post-anchor checkpoint values are floored at
the anchor's R_M, uniformly." The statement defines `s*` nowhere and states
no hypothesis on it. T-orbit of 3: `3, 5, 8, 4, 2, 1, 2, 1, ...`.

- `v(3) = v_2(4) = 2`. `D3(3) = max_k (3 v(T^k 3) - 2k)`: the terms are
  `6, 1, -4, -6, -8, -7, -12, -11, ...`, so `D3(3) = 6 = 3 v(3)`: index 0 is
  a pd time.
- `v(1) = v_2(2) = 1`. `D3(1)`: terms `3, -2, -1, -6, ...`, so
  `D3(1) = 3 = 3 v(1)`: index 5 is a pd time.
- Floor at `s* = 0`, `k = 5`: `x_k^24 (x_k+1)^15 = 2^15 = 32768` against
  `x_s^24 2^{15 v(x_s)} = 3^24 2^30 = 303256405652583481344`. False. In log
  form `log2(x_k+1) = 1.0 < (8/13) R_M(3) = 1.7446`.
- The window is not Phi-funded (`Phi_pd(1) = 2^15 < Phi_pd(3) = 3^24 2^30`),
  which is exactly why the proof's hypothesis "`s*` chosen with `Phi_pd`
  minimal among the pd times" is load-bearing and its absence from the
  statement is a real defect, not a presentation slip.
- Second witness of my own choosing: orbit of 7 (`7` is pd, `D3(7) = 9 =
  3 v(7)`), later pd time at index 11 (`x = 1`): floor false.

**Is the literal reading fair?** Yes. [d1] is a consequence sentence and
therefore a claim surface on its own. Reading "the floor" as carrying (d)'s
funded hypothesis would make [d1] an empty restatement of (d), while the
sentence's second half asserts an unconditional floor on all post-anchor
checkpoint values. The proof page itself supplies the missing hypothesis,
confirming the intended sentence is the stronger one. A counterexample to the
frozen sentence exists, so under the grading law this is a disproof of the
frozen statement (refuted-as-stated), not merely a proof defect.

**D3 attainment (pd is well defined).** The witness relies on `D3` being a
maximum. Re-derived: at an odd step `x+1 -> (3/2)(x+1)`, at an even step
`x+1 -> (x+2)/2 <= x+1`, so `x_k + 1 <= (3/2)^k (x_0+1)` and
`3 v(x_k) - 2k <= 3 log2(x_0+1) + k (3 L3 - 5)` with `3 L3 - 5 < 0`
(certificate `3^15 < 2^24`, exact). The terms tend to minus infinity; the
maximum is attained. This also certifies the author's backward-recursion
upper seed `3 bit_length(x_L+1)`, so the author's pd set is exact and the
reviewer's forward recount (45,514 / 17,362 / 6,458, reproduced on my rerun)
is a structurally distinct confirmation.

**The (d) floor and drop bound (the clause [d1] hangs on).** Re-derived:
funded means `x_k^24 2^{15 v_k} >= x_s^24 2^{15 v_s}`; LOCK gives
`2^{15 v_k} <= (x_k+1)^15`; hence `x_k^24 (x_k+1)^15 >= x_s^24 2^{15 v_s}`,
and with `log2 x_k <= log2(x_k+1)`, `39 log2(x_k+1) >= 24 R_M(x_s)`, so
`log2(x_k+1) >= (8/13) R_M(x_s)`. Drop: `24 Delta + 15 Delta v >= 0` and
`Delta v <= Delta + C_s` give `39 Delta >= -15 C_s`. Both correct; no pd
hypothesis used. With the proof's minimality hypothesis restored, [d1] is
an immediate corollary of (d), as the reviewer says.

**Route 2 transfer sentence (finding 3).** I agree the proof's "adding the
finitely many windows crossing the shift" is wrong as written: every window
from `s` longer than the shift crosses it. The conclusion is recoverable
(a dip from `s` of length `m + N'` is an `eps'`-dip from `s'` for any
`eps' < eps` once `N'` is large; then apply Route 2 at `eps'`), and Route 1
proves (b) from the original anchor without re-anchoring, so (b)'s truth is
unaffected. Minor, correctly classified.

**C-to-T transfer of L63(ii) (Route 1's finiteness).** Re-checked: the
odd-step values of the C-orbit of `x_s` are exactly the odd T-values, pairwise
distinct on a divergent orbit by L29(i), so
`eta~_N <= (1/2 + (1/6) ln O)/ln 2 <= 0.7214 + (1/6) log2 N`, and
`eps L3 N - (1/6) log2 N <= log2 x_s + 0.7214` has finitely many solutions.
Sound.

**Reruns.**

- Author evidence, full mode, from the extraction folder with the stated
  line: exit 0, "ALL CHECKS PASS (9 checks)", frozen counts 20,325 / 17,362 of
  45,514 / 6,458 / 30,000 / 420 reproduced; about 7 s.
- Reviewer's `attacks.py`: exit 0; A3 reproduces the witness; A5 reproduces
  the LP5 triple and reports 331,049 literal-[d1] violations on the author's
  own battery (first: orbit of 3, indices 0 and 5); A7 finds no violation of
  (a), (e) or the IDENTITY on 3,000 random windows.
- The three planted-control mutants each exit 1 (LP5 `15 -> 14`; LP6 without
  the factor 2; LP5 anchored leg with the first pd time in place of the
  Phi-minimal one). The last is the direct machine confirmation that the
  evidence passes only because it encodes the hypothesis the statement omits.

**Smaller statement inaccuracies I confirmed** (all in the reviewer's
findings, all correctly marked not load-bearing): `eta~_N > 0` fails for a
window with no odd step (`2^10`, `N = 5`); "the unconditional
`3 Delta v <= 2N`" fails on `14 -> 7` (`v(14) = 0`, `v(7) = 3`) and holds
only from pd anchors; the LP0 certificate `372^24 < 2^39 123^24` proves
`delta*_41 > 8/13`, not `delta*_41 < 1/L3`.

## 4. Dependency reading

L29 and L63 stand at `proved`, tier 1, no stale mark, both in the frozen
`collatz/standing.md` as of 2026-09-18T14:25:53Z and in the live ledger
of the main checkout (`collatz/standing.md`, `collatz/lemmas.md`, and the
two cards' front matter as of 2026-09-18T19:46:23Z, read-only). The
reviewer's (e) is confirmed under the live reading; the consumed clauses
are L29(i) and L63(ii), both stated in the premises' frozen statement
fields.

## 5. Verdict accepted

**refuted-as-stated** on clause [d1] of the frozen L521 statement as of
2026-09-18T14:25:53Z: the sentence asserts an unconditional floor at an
undefined anchor `s*` and is false; the witness is the T-orbit of 3 with
`s* = 0`, `k = 5`, `2^15 < 3^24 2^30`, rerunnable by the reviewer's
`attacks.py` (A3), by `grader_check.py`, and by the planted control
`mut_lp5_firstpd.py`.

Every other clause (LOCK, IDENTITY, (a), (b) with both routes and the
necessity witness, (c) in its auditable reading, (d), [d2], (e)) survived
the commissioned attacks. The reviewer's prospective sentence that the
repaired text would read refutation-failed is advisory only; it is not an
acceptance of any statement.

## Conditions and notes for the integrator

1. No tier is asserted. Correct L521's status and tier to what the record
   warrants: the frozen statement is refuted-as-stated on [d1]; the claim
   remains author-recorded (tier 0) for the surviving clauses. Do not carry
   any tier-1 wording from this grade.
2. A repair must carry the hypothesis in the statement itself: `s*` is a pd
   time of minimal `Phi_pd` among the orbit's pd times (or the statement
   must otherwise define `s*` so that every `[s*, k]` is funded). A repaired
   statement is a new frozen subject; tier 1 for it requires its own
   refutation-charge review and grade, not a re-reading of this report.
3. The repair should also fix the other frozen-text inaccuracies the review
   found, so the next review is not spent on them: `eta~_N >= 0` (finding 8);
   "unconditional `3 Delta v <= 2N`" should read "pd-anchored" (finding 4);
   the (e) forcing sentence holds only as a liminf or sustained-density
   statement (finding 7); the proof's Route 2 transfer sentence (finding 3);
   the clause label "L29(1)" should read "L29(i)" (finding 9); the LP0
   certificate label (finding 11).
4. Reassess consumers by what they actually read. The card body I read
   (outside the reviewer's subject) names L308 (consumes the (e) ceiling),
   L309 and L305 (reads [d2]); none is described as reading [d1]. The card's
   Significance paragraph attaches the label "[d1]" to the (d) drop bound
   rather than to the anchored-floor sentence; reconcile that prose with the
   repaired statement.
5. The reviewer's independent code (`work/attacks.py`, `work/route2_shift.py`,
   the three mutants) and this grade's `grader_check.py` are what make the
   refutation rerunnable; preserve them with the filed record under the
   claim's `evidence/verify/`, identifying the subject by date
   (2026-09-18T14:25:53Z) and the paths above, and naming reviewer and grader
   by role and model only.
