---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review/grade
title: L335 — grade of the refutation-charge whole-claim review
desc: |
  Grade of the L335 refutation-charge review as of 2026-09-18T14:25:53Z by
  a separately spawned fresh-context session (Claude Fable 5.1): contract
  and independence checks, two disclosed exposures ruled immaterial, reruns
  of the author evidence and the reviewer's checks, the grader's own
  re-derivation of the (f) exponent defect and of the surviving (b)-to-(c)
  core with its spot-check; grade PASS on the verdict refuted-as-stated; no
  tier asserted; five conditions for integration.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L335 — grade of the refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this grading
assignment. No messages received from any agent; nothing delegated.

- Report graded: `report.md` in this folder (520 lines as graded, before the
  filing front matter; the reviewer's code beside it: `independent.py`,
  `chain_death.py` and the planted controls under `plants/`, filed as unified
  diffs against the frozen `evidence/main.py` with their logs).
- Subject: the paths below as of 2026-09-18T14:25:53Z (a read-only worktree of
  the repository as it stood on that date; `git status --short` empty; the
  L335 folder has no diff against HEAD). Repository-relative paths:
  collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md
  (statement field), `_proof.md`, `evidence/_index.md` (minus the verify/ row),
  `evidence/main.py`; premise statement fields of L325, L329, L330 and the
  undeclared proof-cited L327 under collatz/theory/g2_divergence/div/; the
  L325, L329, L330 rows of collatz/standing.md.
- Review type: refutation-charge whole-claim review (not a Lean fidelity
  audit; the card has no `lean:` pin).

## Grade: PASS

The report meets the full contract, its independence record holds, and its
verdict — **refuted-as-stated**, narrowly, on the closing consequence sentence
of clause (f) — is warranted by what I re-derived and re-ran. No tier is
asserted (see below).

## (1) Contract check — every part present

- Subject block: reviewer role and independence facts (fresh context, Claude
  Fable 5.1, no messages, no delegation), frozen revision with its
  verification, the extraction's nine files, the paths they name, the exact
  scope and convention (setting per L329; GUARD; FENCES; `[map: ...]`),
  reviewer code location and rerun line, author-evidence rerun lines with
  results. Present.
- (a) Restatement: clause-by-clause with quantifiers, the "ALL odd integers
  of a block" scope, the orbit-corollary hypothesis, the fenced sharpness
  datum, GUARD and FENCES. Present and faithful (checked against the frozen
  statement field; the extraction's statement is byte-identical to the card's
  field plus a preparer note that no Conventions paragraph exists).
- (b) Checklist verdicts: all seven canonical modes, all twelve named
  patterns, the Collatz-specific 2-adic item, and the two neighbouring
  disciplines each carry an explicit verdict. Present.
- (c) Weakest steps: three re-derived (arcs -> residue classes -> count; the
  integer interface (a)(iv); the (e) Abel layers and tails). Present.
- (d) Strongest attack: the failed attack on the (b)->(c) composition and the
  successful attack on the (f) exponent, with witness. Present.
- (e) Dependencies: every consumed premise mapped to the clause consumed, with
  the tier read; L330 reported under both the frozen and the pending-accepted
  reading; L327 (undeclared) resolved as not load-bearing. Present.
- Attacks run (twelve, itemised), numbered Findings 1-7, verdict spelled in
  full, Limitations, Independence section. Present.

Minor imprecision, not void: the subject block lists paths as the wiki names
(`theory/...`) rather than repository-relative (`collatz/theory/...`); they
resolve unambiguously because `collatz/` is the wiki root. The filed record
should use the repository-relative form.

## (2) Independence check

The report discloses exactly what was read: the frozen extraction, the two law
pages (wiki/verification.md whole; wiki/anatomy.md by a line range covering
'Tiers' and the tail of the preceding general 'Evidence' section), and the
four `tools/` files the evidence imports. It states that no card body,
research page, `evidence/verify/` folder, review or grade was opened and that
no tree-wide search was run. Nothing in the report's content could only have
come from excluded material: every finding is traceable to the frozen
statement, proof and evidence bytes (I verified the quoted proof sentences and
the `main.py` ranges directly). The reviewer's attack directions (the exponent
in (f), the finite grid in (c), the quoted census) follow the frozen bytes.

Two disclosed exposures, ruled on here by the content test:

1. The reviewer listed the names of the other review folders beside its own
   scratch folder while checking bytecode-cache timestamps. The names
   are claim ids only; no contents were opened. No sentence of the report
   depends on them, and the L330 dependency was handled under both readings as
   the contract requires regardless. Ruling: immaterial.
2. The anatomy.md line-range read showed the last paragraph of the general
   Evidence section. That is corpus law, not claim material. Ruling:
   immaterial.

The preparer's record (a preparer note in scratch, not part of the reviewer's
subject and not filed) confirms the extraction: proof and main.py
byte-identical to the files as they stood on 2026-09-18T14:25:53Z; the
evidence index minus the verify/ paragraph; the card's own status/tier and
standing row removed; L327 supplied as an undeclared proof-cited row. My own
diff of the extraction against the worktree agrees.

## (3) Mathematical core — grader's own checks

Grader code: `grader_checks.py` in this folder (pure standard library,
exact Fractions, written without reading the reviewer's `independent.py` beyond
its header; `python3 grader_checks.py` exits 0, 18 checks, under 1 s).

**Load-bearing step 1 — Finding 1, the verdict-bearing defect.** The frozen
statement's clause (f) ends: "the capacity-order trivial cap gives linear
divergence -- the hover residual gap is one factor of j^{1+eps} below
capacity." The frozen proof's (f) reads: "The trivial capacity-order cap
(every dwell <= 2^j/3 + 3) gives sum_j L*(j)/3 -- linear divergence -- so
what separates the hover channel from closure is exactly one factor of
j^{1+eps}: D_j <= 2^j/j^{2+eps} suffices, since L*(j)/j^{2+eps} is summable."
Re-derivation: E_min(L) = (L-1) + floor((L-1)/2) <= (3/2)(L-1), so
E_min(L) >= j+1 forces L >= (2/3)(j+1) + 1, i.e. L*(j) >= (2/3)(j+1) + 1
(checked j <= 5000). With the cap D_j = 2^j/j^{1+eps} the criterion's series
is sum_j L*(j)/j^{1+eps} >= (2/3) sum_j j^{-eps}, divergent for every
0 < eps <= 1; numerically the partial sums for eps = 1/2 go 190.0 (j <= 2e4)
-> 378.6 (j <= 8e4) and for eps = 1 go 7.54 -> 8.46, while for exponent 2.5
they stabilise at 1.6952 -> 1.6999. So the claim's own criterion closes the
hover channel at 2^j/j^{2+eps} (a factor j^{2+eps} below the capacity cap of
order 2^j), not at 2^j/j^{1+eps}. The statement sentence is false under the
standard reading of eps (arbitrary eps > 0), and the proof sentence is
internally inconsistent (names j^{1+eps} and then displays j^{2+eps}). The
companion "linear divergence" phrase describes terms growing linearly, not
partial sums. The sentence sits in clause (f), theorem content, after the
displays and before QED (f); under the checklist it is a consequence sentence
and a claim surface. The refutation is exact and the witness is retained. The
verdict category is right: this is a disproof of a sentence of the frozen
statement, not a mere gap in its proof.

**Load-bearing step 2 — the surviving core (b)->(c).** I re-derived the
composition: for odd x in B_j with dwell_j(x) >= L the first L-1 in-block
Syracuse steps have v in {1, 2} and equal f (L329(a) with b_j < gamma_j <=
b_j + 1); the letter word w has no 11 by the unconditional inequality
(3 2^j + 1)/2 > b_j, so E_w >= E_min(L); by Lemma T (L329(c)) all realizers
of w are congruent mod 2^{E_w}; the itinerary is constant on the at most L
half-open arcs cut by S_{L-1} (right-continuity assigns cut points to their
right arc; the seam is a level-0 cut so no arc wraps); a residue class meets
a half-open interval of length l in at most l/2^{E_w} + 1 points; summing
over arcs of total length 2^j gives 2^{j-E_min(L)} + L. Direct integer census
by raw T iteration (not the Syracuse shortcut), j = 2..13, every L: the law
holds with tightest ratio count/bound 0.441 at (j, L) = (13, 3); all
realizers of a common length-(L-1) word are congruent mod 2^{E_w} with
E_w >= E_min(L) and no word contains 11; H_j <= L*(j); gamma_j has dwell 1
at every even j <= 12. Also verified exactly: the (e) tail closed forms
against direct sums (L_0 = 2..39), the four delta' displays and their decimal
comparisons, Display 1's certificate (partial sum + 1/301 = 0.3562... <=
13/12), and Finding 2's uniform argument (W(L-1) >= L+1 for 6 <= L <= 500;
new < old for all L >= 6 on j <= 200, L <= 80; old < new exactly at the seven
named points).

**Finding 2 confirmed as a real proof defect.** The frozen proof supports
"smaller for every L >= 6 at every j" only by "the comparison grid (evidence
check 5, exact integers, j = 2..60, L = 2..40) confirms" plus a growth remark
in L; there is no argument uniform in j. This is the checklist's finite
verification cited beyond base-case coverage. The sentence is true (the
reviewer's two-case reduction to W(L-1) > L + 1/2 is correct and I checked it),
so it is a repair to the proof, not a refutation.

**Finding 3 confirmed.** `main.py` lines 79-80 set the fresh arc scan to
j <= 12, m <= 12 in full mode and the sharpness leg's label quotes the
j = 2..16, m <= 20 census "as recorded"; the retained evidence does not
recompute the datum on its stated range. The datum itself was verified true on
the whole range by the reviewer's forward-refinement route (I reran
`independent.py`: all reviewer checks pass, 12.7 s CPU).

**Evidence rerun.** From a scratch copy of the frozen `main.py` with
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree of the repository as it
stood on 2026-09-18T14:25:53Z>`: `--quick` -> `ALL CHECKS PASS (20 checks)`,
exit 0, 0.30 s user; full -> `ALL CHECKS PASS (20 checks)`, exit 0, 0.34 s
user (Python 3.13.12 with typer present; the undeclared typer dependency of
`import tools` is as the reviewer and the preparer report). The worktree's
tracked files were not touched.

## (e) Dependency standing at grading

Frozen (2026-09-18T14:25:53Z) and live (main checkout of the repository as it
stood on 2026-09-18T19:46:23Z) ledgers agree: L325 proved tier 1
(`Collatz.L325.claim`), L329 proved tier 1, L330 proved tier 0, L327 proved
tier 0; no `standing: stale` mark on any of them. The load-bearing premises
of the surviving clauses are L329(a), (b), (c) and L325(a), all tier 1.
L330(e) is consumed by no proof step (the "remains true" and "widening"
sentences hold from L329(e) and from Display 2), and L327(b)'s figure appears
only in the very remark refuted by Finding 1, whose elementary replacement
(dwell <= 2^{j-1}) needs no L327. Both readings of L330 give the same
verdict. With a refuted-as-stated verdict no tier turns on
this reading; it is recorded for the repaired claim's future review.

## (4) Verdict warranted; (5) tier

- Verdict accepted: **refuted-as-stated**, narrowly — the frozen statement
  of L335 as of 2026-09-18T14:25:53Z contains a false consequence sentence
  in clause (f); every other clause, display, fence and the GUARD survived
  the commissioned attacks under the full contract.
- Tier: **declined**. A refuted-as-stated verdict warrants no tier 1; L335
  stays at tier 0. This grade is not a tier-1 acceptance of any repaired
  statement: a report remains about the bytes it assessed, and repaired bytes
  need their own assessment before a tier assertion.

## Conditions for integration

1. Record the exact defect on the card: the (f) closing sentence "the hover
   residual gap is one factor of j^{1+eps} below capacity" is false as
   worded; the claim's own criterion gives j^{2+eps} (cap 2^j/j^{2+eps}
   suffices; 2^j/j^{1+eps} fails for every 0 < eps <= 1). Set status and
   tier to what the record warrants under wiki/verification.md 'Grading and
   claim standing'; do not present (a)-(e) as refuted — they are not.
2. Repair, if the author chooses to: replace j^{1+eps} by j^{2+eps} in the
   statement and the proof, and replace "linear divergence" by "terms growing
   linearly" (or drop it); insert the uniform-in-j two-case comparison
   argument in the (c) proof (Finding 2); set `main.py`'s full-mode arc
   ranges to cover the stated sharpness census j <= 16, m <= 20 (Finding 3);
   either declare L327 as a cited-context row or reword the capacity remark
   (Finding 5); consider moving the EXPLORATORY clause (g) out of the
   statement field, since a future tier assertion on the field would cover
   text the proof does not establish (Finding 4).
3. Any tier-1 assertion on the repaired statement requires a fresh
   whole-statement review of the repaired bytes under the contract, graded by
   a distinct grader. That assignment may include this report's attacks as
   the explicit second-cycle exception and should require structurally
   different ones.
4. File this report and grade under
   `collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/`
   with the reviewer's `independent.py` as a retained leg, identifying the
   subject by its date (2026-09-18T14:25:53Z) and repository-relative paths,
   with names of seats, sessions and harnesses removed and the verdict words
   spelled in full. Note the two immaterial exposure rulings above in the
   record's index and the card's Standing paragraph.
5. The card's existing Standing paragraph as of 2026-09-18T14:25:53Z
   describes an earlier unretained review with "zero precision findings";
   reconcile that prose with Finding 1 in the same change.
