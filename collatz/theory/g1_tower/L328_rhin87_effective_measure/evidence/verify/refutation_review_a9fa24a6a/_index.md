---
name: theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a
desc: |
  Independent refutation-charge whole-claim review of L328 at subject
  revision a9fa24a6a: the reviewer's report (verdict refutation-failed,
  seven findings, none load-bearing) and the separate grader's grade
  (PASS, tier 1 asserted for the derivation from Rhin's Proposition (7),
  the CF-control form and the consumption arithmetic under its stated
  hypothesis), both by fresh-context sessions identified by role and
  model, with both runnable checks; the record of L328's tier-1 standing.
tags: []
sources: []
created: 2026-09-18T04:15:00Z
updated: 2026-09-18T04:15:00Z
---

# theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/_index|..]]

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/grade|grade]]: Grade of the L328 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks (the reviewer's over-read of the card body ruled non-voiding),
the grader's own exact re-derivation of every load-bearing step and
reruns of the author evidence; grade PASS asserting tier 1 for the
derivation from Rhin's published Proposition (7), the CF-control form
and the consumption arithmetic under its stated hypothesis, with filing
conditions.

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/grader_check.py|grader_check.py]]: ...

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/indep_check.py|indep_check.py]]: ...

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/report|report]]: Refutation-charge whole-claim review of L328 at revision a9fa24a6a by a
fresh-context session (Claude Fable 5.1): Rhin's Proposition (7) checked
against the held primary and the pinned Wu page, the Case B seam to
q = 2000, the kappa bracket two-sidedly, a convergent counterexample
search, the consumption arithmetic by a third route, the evidence rerun
and six planted controls; eleven attacks with a runnable check; verdict
refutation-failed, seven findings, none load-bearing.

***

**Subject.** L328 at revision `a9fa24a6a`
(`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), read from a read-only
checkout of that revision. The subject is the `statement:` field of
`collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md` (status
proved, tier 0, `depends_on: []`, no Lean declaration) with its exactness
convention (x^(14.3) is the positive t with t^10 = x^143). Paths read: the
card's front matter (the whole card was displayed; the over-read is
disclosed in the report and ruled on in the grade), `_proof.md`,
`sources_and_sharpening.md`, `evidence/_index.md`, `evidence/main.py` (run
in both modes) and `evidence/assets/wu2000_p82_prop_III_1_1.png`; the
header and the L328 row of `collatz/standing.md`; the cited premise's
library card `collatz/library/rhin_1987_pade_effective_measures/proposition.md`
and printed pp. 159-161 of the held PDF
`collatz/library/rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf`;
`sign_log2_form` and `log2_enclosure` in `tools/core/exactlog.py` and
`Checker.finish` in `tools/core/harness.py`; `wiki/verification.md` and the
Tiers section of `wiki/anatomy.md`. The grader read the claim folder, the Rhin
library card and the same PDF pages, the L328 row of `collatz/standing.md`,
`Checker.finish`, `wiki/verification.md` and the Claims, Tiers and Library
cards sections of `wiki/anatomy.md`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks and returned **refutation-failed**:
"The frozen statement's measure clause follows from Rhin's inequality (7)
by an exact chain whose every step I re-derived (A4-A6) and whose two
machine-certified constants I recomputed by an independent route (A6, A9);
the transcription of (7) matches the primary and the pinned restatement
exactly, and the proof uses no more than (7) states (A1-A3). No
counterexample exists in the certified range and none can exist beyond it
if (7) holds (A7)." The strongest attack was on the imported premise: a
hidden height threshold, a u0-inclusive height convention, a
multiplicative constant or a non-natural logarithm in (7), any of which
would break Case B at small p; the primary's p. 160 shows (7) with the
hypothesis H = max(|u1|, |u2|) >= 2 alone, the H0 clause attached to (8)
only. The seven findings are wording, disclosure and harness-coverage
notes: the statement's "equivalent consumption interface" overstates the
reverse direction of the CF-control form (Finding 1: the control implies
the measure with the same exponent but not provably the constant 360); the
kill consequence is conditional on the unstated depth-reduction formula, a
qualifier the `desc` drops (Finding 2); the measure legs of the evidence
have no failing input at the claimed constants (Finding 3); the
consistency leg's rationale is a guard, not a theorem (Finding 4); the
evidence docstring, `evidence/_index.md` and the card's Standing
characterized an earlier verifier pass of which no record was retained
(Finding 5); `L3` as notation collides with a claim id (Finding 6); the
primary prints H >= H0 where Wu prints H > H0 on the unused companion (8)
(Finding 7). The grader (separately spawned fresh-context session, Claude
Fable 5.1; `grade.md`) graded the report **PASS** and asserted **tier 1**:
"Tier 1 covers the derivation from Rhin's published Proposition (7) to
EIM(14.3, 360, 1), the CF-control form, and the consumption arithmetic
under its stated hypothesis. It does not certify Rhin's proof (read status
'claims checked; proof not verified') nor the u=1 depth-reduction formula,
whose provenance the statement places with the reduction." Tier 2 is not
asserted: no kernel proof exists for L328. The grader's own exact
re-derivation (`grader_check.py`) confirmed the Case A floors, the Case B
hypothesis seam exhaustively for q <= 3000 and p in [-10, 3q] (a range
containing the reviewer's q <= 2000, p in [-5, 2q + 5], though the grade
calls it disjoint), the transcription of (7) from a rendering of the held
PDF's p. 160, the kappa bracket with an own series for ln 2
((8/5)^13.3 ln 2 = 359.4357..., so 360 is valid and 359 is not), the CF
control and the measure on the first fifteen convergent pairs, and the
consumption arithmetic (floor(100 T) = 29404, T in (294.03, 294.05)); it
reran the author evidence in both modes and three of the planted controls.

**Independence ruling.** The reviewer disclosed printing the whole card,
which exposed the Significance, Provenance-grade, How-to-verify, Standing
and Roadmap prose the assignment excluded. The grader ruled the exposure
non-voiding: the material is committed content of the frozen subject's own
card, reached by one display of a listed file; its only
verification-flavored content, the author's description of an earlier
unretained pass, added no anchor the allowed set (the evidence docstring
and `evidence/_index.md`) did not already carry, and every seam it named
is enumerated in the allowed statement field; the report's attacks derive
from the statement, proof, evidence and primary source, and the grader
reproduced the load-bearing ones from those files alone; Findings 1, 3, 4,
6 and 7 do not appear in the exposed prose, and Finding 5 faults it. The
grade records that the strictest reading of the law would grade WITHHELD
and rejects that reading because the content test is met with margin. The
source-fidelity reads outside the literal list (the Rhin library card, the
primary's pp. 159-161, the two `tools` routines and `Checker.finish`) were
ruled required inputs of the commissioned transcription check and not an
excluded category.

**Dependency rows.** `depends_on: []`. The report derived the consumed rows
from the frozen bytes and found none: the statement field, `_proof.md`,
`evidence/main.py` and `evidence/_index.md` cite no claim id, and `L3`
occurs only as notation for log2 3; `sources_and_sharpening.md` links
library pages only. The subject's own row at `a9fa24a6a` read
`| L328 | rhin87 effective measure | g1_tower | proved | 0 |  |`, and the
live ledger read the same row, no stale mark, at grading and at this filing
before the regeneration that follows it. The external premise, Rhin 1987
Proposition (7), is a published theorem consumed as published (library read
status "claims checked; proof not verified"); the u=1 depth-reduction
formula with its 53/100 constant is the explicit hypothesis of the
consumption clause. Neither is a ledger row. Nothing prospective applies.

**Filing order.** L376 (`depends_on: [L328]`) holds a graded
refutation-charge review at the same subject revision whose tier-1
acceptance is conditional on L328 standing at tier at least 1 with no stale
mark; that grade names the order L328 first, then L376, with no new review
of L376 needed. L328 is filed and set to tier 1 first, and L376's card
records the order from its side.

**Reviewed bytes.** The statement field, `_proof.md`,
`sources_and_sharpening.md`, `evidence/main.py` and the pinned page image
are the reviewed bytes, unchanged since `a9fa24a6a`
(`git diff a9fa24a6a HEAD -- collatz/theory/g1_tower/L328_rhin87_effective_measure`
was empty before this filing). This filing changes the card's body (the
Standing paragraph, the How-to-verify sentence naming the harness designs,
and the Roadmap) and `evidence/_index.md`, and adds the `evidence/verify/`
pages and this folder; no mathematical text changed. The grade's second
condition is met on the card and `evidence/_index.md`; the sentence of the
`evidence/main.py` docstring that the claim "has survived" two harness
designs is a reviewed byte and stands unchanged, carried as an open Roadmap
item on the card. The wording repairs the grade recommends (Findings 1, 2
and 6) are not applied; the card's Standing carries Finding 1 as a body
note.

**Legs.** `indep_check.py` is the reviewer's independent check, filed from
the report's "Independent check code" block unchanged: exact integer window
comparisons and the 1/205 identities, the kappa bracket two-sidedly against
a 36-digit rational bracket of ln 2, a 30-term continued fraction of log2 3
from a 120-digit decimal with the CF control on 27 pairs and the slack
ratio on 28 convergents, the consumption product's bit length, and the Case
B seam exhaustively for q <= 2000. `grader_check.py` is the grader's
spot-check, filed from the grade's "Grader spot-check code" block
unchanged: the same floors and identities, the seam for q <= 3000, an own
series for ln 2 (sum of 1/(k 2^k), 200 terms) for the kappa bracket, an
integer Gauss-map continued fraction with no series and no floats for the
CF control and the measure on convergents, and the consumption arithmetic.
Neither reads a repository file or imports outside the standard library,
so no path maintenance was needed; each runs from this folder:

```sh
python3 indep_check.py
python3 grader_check.py
```

`indep_check.py` prints the values quoted in the report's A5-A9 and ends
`all independent checks pass`; `grader_check.py` prints the values quoted
in the grade's section 3 and ends `ALL GRADER CHECKS PASS`. At this filing
both ran from this folder under Python 3.13 and exited 0 (about 3 s and
52 s). The author evidence, run from the repository root with
`PYTHONPATH=.` in both modes, exited 0 with `ALL CHECKS PASS (11 checks)`
at this filing, as at `a9fa24a6a`. The six planted controls the report
describes were one-edit scratch copies of the frozen `evidence/main.py`
and are not filed; the report's A11 records the recipe and the exit codes.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`a9fa24a6a`, under the full report contract: restatement, a checklist with
every mode and pattern given a verdict, three re-derived weakest steps, the
strongest attack, the dependency reading, and eleven attacks with runnable
independent checks. Its PASS grade is the tier-1 acceptance for L328. It
covers the derivation from Rhin's published Proposition (7) to
EIM(14.3, 360, 1), the CF-control form as the forward implication, and the
consumption arithmetic as conditional on the u=1 depth-reduction formula.
It does not verify Rhin's Pade-approximant proof or the Dubois-Toffin
computation it cites, does not review the depth-reduction formula, and
asserts nothing about tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the texts, the
grade's path to the report is this folder's path, and the grade's
evidence-rerun line names the frozen checkout's `tools/__init__.py` instead
of a path outside the repository; one line of the report split at a hyphen
is re-wrapped (whitespace only). The report's Limitations sentence saying
the script is quoted rather than filed, and the two rerun sentences that ask
the reader to save the quoted code as `indep_check.py` and `grader_check.py`,
describe the review time; both scripts are filed here under those names. No
other text changed. Reviewer and grader are identified by role and model
only.
