---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/grade
title: 'Grade: L335 refutation-charge whole-claim review'
desc: |
  Grade of the L335 refutation-charge whole-claim review as of
  2026-09-18T23:06:10Z by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks with the content
  test, the disclosed exposure ruled immaterial, the grader's own
  re-derivation of the two load-bearing steps, reruns of the author
  evidence and both reviewer legs, an arc-by-arc program of its own, and
  a ruling on clause (g); grade PASS, tier 1 asserted with five filing
  conditions.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# Grade: L335 refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this
  assignment.
- **Report graded:** `report.md` in this folder
  (`collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/`),
  with the reviewer's legs beside it
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Subject:** L335 as of 2026-09-18T23:06:10Z, read in a read-only
  worktree of the repository as it stood on that date, paths under
  `collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/`:
  the `statement:` field of `_index.md` with the body's scope paragraph,
  `_proof.md`, `evidence/_index.md` (standard cut), `evidence/main.py`;
  premises: the `statement:` fields of L325, L329, L330 and their rows in
  `collatz/standing.md`.
- **Grade: PASS.** **Tier asserted: 1** (this PASS is the tier-1
  acceptance under `wiki/verification.md`, "Grading and claim standing"),
  subject to the conditions listed at the end.

## 1. Subject fidelity

- The worktree held the repository as it stood on 2026-09-18T23:06:10Z;
  the claim folder and `collatz/standing.md` were unchanged since that
  state.
- The extraction's `_proof.md` and `evidence/main.py` are byte-identical to
  the files as they stood on 2026-09-18T23:06:10Z; the extraction's
  statement text equals the frozen `statement:` field (checked by parsing
  the front matter); the extraction's `evidence/_index.md` is the frozen
  file with only the `verify/` link paragraph removed (the standard cut).
- The three premise rows in the extraction equal the live
  `collatz/standing.md` rows as of 2026-09-18T23:06:10Z: L325,
  L329, L330 all `proved`, tier 1, no `(stale)` mark. L327 reads
  `proved`, tier 0.

## 2. Contract check (every required part present)

| Part | Present | Note |
| --- | --- | --- |
| Subject block: role, independence facts, revision, repository paths, exact scope and convention, code location and rerun instructions | yes | Read set and not-read list stated explicitly; rerun lines given for the author harness and both reviewer legs. |
| Independence section | yes | Allowed vs read material, subject unchanged, exposures disclosed (see section 3). |
| (a) Restatement | yes | Clause by clause with quantifiers, the (g) label, GUARD and FENCES. |
| Attacks | yes | Thirteen named attacks with outcomes, including a structurally different reproduction route (forward refinement vs the author's backward chain) and five planted controls. |
| Findings, numbered, with severity and load-bearing status | yes | Eight findings; none load-bearing. |
| (b) Checklist verdicts | yes | Every canonical mode, every named pattern, the Collatz-specific item, and the two neighbouring disciplines each get an explicit verdict or an explicit "inapplicable". |
| (c) Weakest steps re-derived | yes | Three: the arc-constancy argument of (b), the arc-plus-Lemma-T count of (c), the Abel summation and tails of (e); plus the comparison algebra. |
| (d) Strongest attack | yes | The (b)/(c) cut-set attack by forward refinement, and why it failed. |
| (e) Dependencies | yes | Table with the reading used (frozen rows as of 2026-09-18T23:06:10Z), consumed vs compared, and the undeclared L327 disclosure. |
| Verdict, spelled in full | yes | refutation-failed. |
| Limitations | yes | Seven. |
| Independence facts summary | yes | |

No part is missing. The report is not void.

## 3. Independence check

- The reviewer names its read set exhaustively: the eight extraction files,
  `wiki/verification.md`, the Tiers section of `wiki/anatomy.md`, four
  files of `tools/` (the package the evidence imports) and directory
  listings of `tools/`. It did not open the card's `_index.md` body, any
  other card, `collatz/lemmas.md`, the live `collatz/standing.md`, any
  `evidence/verify/` folder, or any review or grade. No tree search, no
  delegation, no messages from other agents.
- **Disclosed exposure and ruling.** The assignment note quoted the
  statement fields of L327 and L93, marked as undeclared citations. Both
  claims are cited in the frozen statement itself (L327 in FENCES and the
  scope paragraph, L93 in the scope paragraph), so their existence and
  role were visible from allowed material. Content test: nothing in the
  report could only have come from those quotations; Finding 4 and the
  (e) row for L327 rest on the frozen statement and proof text; no attack
  direction follows from them. The reviewer's own stronger check on the
  one place L327's figure could matter (the coprime-to-3 count in attack
  9) is arithmetic the reviewer did itself. **Ruling: immaterial.**
- Contamination test on content: the report nowhere refers to the earlier
  graded review as of 2026-09-18T14:25:53Z, the (f) repair history, L343
  or L348, or any card standing text -- all of which the card body carries
  and the reviewer says it did not read. Consistent with the disclosed
  read set.
- Frozen subject unchanged: confirmed in section 1.

Independence is satisfied.

## 4. Mathematical core (grader's own checks)

I did not take the verdict on trust. Checks performed:

**Author evidence rerun.** From the extraction copy and from the frozen
folder, `PYTHONPATH=<worktree> python3 main.py --quick` and `python3 main.py`
both exit 0 with `ALL CHECKS PASS (20 checks)` (Python 3.13.12 with typer
0.27.0 importable). The worktree's own `.venv` lacks `typer`, so the
`tools` import fails there; this confirms the reviewer's Finding 8 (an
undeclared third-party dependency reached through `tools/__init__.py`).
I counted the `checker.check` calls: 20, matching the reported line.

**Reviewer legs rerun.** `python3 leg_ab.py` and `python3 -u leg_cdef.py 20`
reproduce `leg_ab.out` and `leg_cdef.out` line for line (timing lines
aside). The five planted copies differ from `main.py` by exactly the
one-line defects the report describes, and their recorded outputs match
the report (planted 1 passes; 2, 4, 5 fail the named checks; 3 raises
`ValueError` from `syr_step`).

**Re-derivation of the two load-bearing steps.**

1. *(b) itineraries constant on the arcs of S_m.* On the circle C_j, f is
   continuous everywhere except the seam (left limit at gamma_j is
   2^{j+1} = seam = f(gamma_j); at the seam the jump is exactly the 1/4
   gap). The letter changes only at gamma_j and at the seam. So a letter
   change at step k inside an arc A forces f^k(A) to meet {seam, gamma_j}
   or f^i(A) to meet the seam for some i < k, i.e. A meets
   f^{-k}(gamma_j), f^{-k}(seam) = f^{-(k-1)}(gamma_j) or f^{-i}(seam) --
   all in S_m for k <= m-1. Injectivity gives at most one f^{-k}(gamma_j)
   per level, so |S_m| <= m+1. Right-continuity (both cells and both
   branch domains closed on the left, f increasing on each) assigns each
   cut point its right arc's itinerary. Hence p_j(m) <= m+1. Sound; the
   reviewer's re-derivation agrees.
2. *(c) arc plus Lemma T.* An odd x with dwell_j(x) >= L makes L-1 in-block
   Syracuse steps; by (a)(iv) each equals f(x) with valuation equal to the
   region letter, so its (L-1)-letter word is the itinerary of its
   half-open arc. E_w >= E_min(L) because a 1-letter is always followed by
   a 2-letter: this is pointwise, f([2^j, gamma_j)) = [(3 2^j+1)/2, 2^{j+1})
   lies inside [gamma_j, 2^{j+1}) since 9 2^j + 3 >= 8 2^j - 2. Lemma T
   (L329(c), as stated) puts all realizers of w in one class mod 2^{E_w};
   a class mod 2^E meets a half-open interval of length ell in at most
   ell/2^E + 1 points; summing over at most L arcs of total length 2^j
   gives 2^{j-E_min(L)} + L. Sound.

   One observation the report glosses: the proof cites L329(b) for no-11,
   and L329(b) is quantified over internal words of j-runs on
   distinct-values orbits, whereas (c) counts arbitrary odd x of a block.
   The fact actually needed is the pointwise inequality above, which
   L329(b)'s own parenthetical states ("after an in-block 1-letter,
   (3x+1)/2 > b_j exactly: 9 2^j + 3 > 8 2^j - 4") and which I verified
   exactly for j = 2..200. No hypothesis is missing; the citation is to a
   statement that contains the pointwise fact. Not a defect in the claim
   or the proof.

**Grader's own program** (`grader_checks.py`, filed beside this grade; exact
rationals, no `tools` import, ~3 min): for every j = 2..14 and every L up to
the block's maximum dwell + 1 it builds S_{L-1} by its own backward chain,
forms the half-open arcs, and for each arc checks (i) every odd realizer's
integer letters equal the arc's itinerary, (ii) the arc word has no 11 and
letter sum >= E_min(L), (iii) all realizers in the arc lie in one residue
class mod 2^{E_w}, (iv) the per-arc count is <= len/2^{E_w} + 1, and (v)
the assembled sum is <= 2^{j-E_min(L)} + L: all hold (tightest ratio 0.443).
A third route to (b) -- distinct itineraries of all points of B_j with
denominator 64, j = 2..12, m <= 14 -- never exceeds m+1. Also recomputed
exactly: L*(j) <= (2/3)(j+1) + 2 for j <= 20000; the tail recurrence to
L_0 = 80; the four delta' displays and their decimal bounds; the (e) mass
bound for every 2 <= L_0 < L*(j), j <= 14; the 13/12 certificate
(0.35621... <= 13/12); the comparison grid to j, L <= 120 with exactly the
seven named old-law points and strict new < old for all L >= 6. All agree
with the report.

**Hand checks of the remaining clauses.** (a)(i)-(iv) algebra, the (d)
ceiling bound (ceil(y) <= y + 2/3 when 3y is an integer), the Abel
summation of (e), both tail closed forms, the (f) telescoping tail
(sum_{n >= 302} 1/n^2 < 1/301), the term lemma at n >= 9, and the
comparison two-case argument with W(m+1) - W(m) = W(m-4) for m >= 5 all
re-derive as the proof states. The consequence sentence "terms growing
linearly" holds for any cap c 2^j, so the uncited figure 2^j/3 + 3 in
Display 2 is not load-bearing (the trivial cap dwell <= 2^{j-1}, the number
of odd integers in B_j, already gives terms L*(j)/2).

**Findings.** I concur with all eight findings and their severities. None
is a defect in a load-bearing step of (a)-(f); none is a counterexample.
Finding 1 (the sharpness census is quoted, not recomputed, by `main.py`)
is an evidence-coverage gap on a fenced datum, and the reviewer's
`leg_ab.py` verifies the datum on its whole quoted range. Finding 6 (two
census legs cannot fail on their range) is correct and the clauses are
warranted by the proof. Finding 4 (L327 cited, undeclared): L327 is a
limitation citation, not consumed by any proved inequality, so it is not
an (e) citation and its tier 0 does not fail the audit.

**Ruling on clause (g).** The reviewer asked the grader to rule on
exploratory text inside a `statement:` field. The clause is labelled by
the statement itself "EXPLORATORY -- program bookkeeping at framing grade,
not theorem content", and its one unproved quantitative sentence
("mass mu_j forces non-hover dwells <= c log(1/mu_j) ...") is a forcing
phrasing that is neither proved nor presented as proved. It is therefore
not the canonical failure "heuristic presented as proof", and the verdict
stands. But a tier assertion covers the statement field, so I rule as
follows: this acceptance certifies clauses (a)-(f), the GUARD and the
FENCES as theorem content; clause (g) is carried under its own label and
is **not** certified by it. The card's Standing must say so (condition 3).
Whether (g) moves out of the statement field is a placement decision for
the maintainers (the card's Roadmap already carries it); moving it would
change the frozen text and is handled by the integrator under the
frozen-statement rule, not by this grade.

## 5. Dependencies as of 2026-09-18T23:06:10Z

| Row | Standing | Use in L335 | (e) citation? |
| --- | --- | --- | --- |
| L329 | proved, tier 1, not stale | (a) letter dichotomy, (b) no-11 (pointwise fact inside its parenthetical), (c) Lemma T; W and its recurrence in the comparison | yes, satisfied |
| L325 | proved, tier 1, not stale | (a) distinct values, for the orbit corollary of (c) and for (f); (c)(5) as the currency of (f) | yes, satisfied |
| L330 | proved, tier 1, not stale | (e) compared and widened; no proof step consumes it | no (declared; harmless) |
| L327 | proved, tier 0 | limitation and comparison text only | no |
| L93 | context only | scope paragraph | no |

## 6. Verdict on the report

**PASS.** The report meets the complete contract, its independence record
is satisfied with the one disclosed exposure ruled immaterial, and its
verdict refutation-failed is warranted by what I checked: the two
load-bearing steps re-derive, the author evidence and the reviewer's legs
rerun as reported, and my own arc-by-arc program exercises the exact
mechanism of (c) without finding a defect.

**Tier asserted: 1**, for the statement field of L335 as frozen on
2026-09-18T23:06:10Z, with clause (g) carried as labelled exploratory
text and not certified. This grade is the acceptance; the card cites it
and asserts no tier of its own.

## 7. Conditions

1. **Dependency rows at filing.** L325, L329 and L330 must still read
   `proved`, tier 1, with no `(stale)` mark in the live `collatz/standing.md`
   when the acceptance is filed. They do as of 2026-09-18T23:06:10Z; if any
   has changed, this grade is governed by that condition and the integrator
   holds the promotion.
2. **Retained legs.** The reviewer's `leg_ab.py` and `leg_cdef.py` with their
   outputs (and, optionally, the five planted copies) are retained under the
   claim's `evidence/verify/` with the report. The whole-range verification
   of the SHARPNESS datum rests on `leg_ab.py`, not on the subject's own
   evidence, so a scratch-only copy does not satisfy the recomputation
   requirement.
3. **Standing text.** The card's Standing records: the acceptance covers
   (a)-(f), GUARD and FENCES; clause (g) is exploratory and uncertified;
   L327 (tier 0) is a limitation citation only, consumed by no proof step;
   L330 is declared but only compared.
4. **Role attribution and identity.** The filed record names the reviewer
   and the grader by role and model only, cites the subject by its date
   (2026-09-18T23:06:10Z) and repository-relative paths, and replaces the
   scratch paths the report uses for its legs with the retained
   repository paths. No per-file hashes, session names or harness names.
5. **Non-binding repair items** (carried forward from the reviewer; none
   affects the tier): extend `main.py`'s arc census to j <= 16, m <= 20 so
   the evidence recomputes the datum it quotes; declare L327 as cited
   context or reword the Display 2 parenthetical to the elementary cap
   dwell <= 2^{j-1}; name the `typer` dependency (or avoid the `tools.cli`
   import path) on the evidence page; consider budget phrasing for the (g)
   forcing sentence if (g) stays in the statement.
