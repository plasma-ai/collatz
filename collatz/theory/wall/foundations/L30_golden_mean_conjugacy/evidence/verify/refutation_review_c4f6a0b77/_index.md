---
name: theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77
desc: |
  Independent refutation-charge whole-claim review of L30 at subject
  revision c4f6a0b77: the reviewer's report (verdict refutation-failed;
  four findings, none load-bearing) and the separate grader's grade (PASS;
  the tier-1 acceptance), both by fresh-context sessions identified by role
  and model, with the reviewer's runnable leg, the seven planted controls as
  run with their outputs, and the grader's immaterial ruling on the
  reviewer's read-set exposure; the record L30's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T13:39:38Z
updated: 2026-09-18T13:39:38Z
---

# theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/_index|..]]

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/grade|grade]]: Grade of the L30 refutation-charge whole-claim review at subject revision
c4f6a0b77 by a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks, an immaterial ruling on the reviewer's
two extra law sections, hand re-derivations of the C-time gluing and of
clause (v) checked on rational 2-adic points, reruns of the author
evidence, the reviewer's leg and two planted controls; grade PASS, verdict
refutation-failed confirmed, tier 1 asserted.

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/independent_leg.py|independent_leg.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/_index|planted/]]: The seven planted controls of the L30 review as the reviewer ran them:
copies of the frozen evidence/main.py at c4f6a0b77, each with one
deliberate error (wrong stationary vector, block 1 -> 01, swapped
Haar-defect expectation, inverted odd-preimage parity, T for C inside the
C-itinerary, bound tightened to (1/2)^ceil(m/2), C-parity words in the
Terras leg), each caught in --quick mode by the check it targets, exit 1,
at review and at filing, with its captured output beside it.

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/report|report]]: Refutation-charge whole-claim review of L30 at revision c4f6a0b77 by a
fresh-context session (Claude Fable 5.1): the level-k bijection, the
C-time gluing and the Markov arithmetic re-derived by hand; ten attacks
with a standard-library leg over every residue class mod 2^k and explicit
non-integer 2-adic points, a closed-form Haar density for nu, a
Lucas-number periodic census and seven planted controls; verdict
refutation-failed, four findings, none load-bearing.

***

**Subject.** L30 at revision `c4f6a0b77`
(`c4f6a0b771395d71e2b878808c0170387a44842f`), read from a frozen extraction
taken from a read-only worktree of that revision. Paths:
`collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md` (the
`statement:` field with the card's Conventions paragraph and its "Scope and
wall discipline" paragraph, cut at its first blank line; nothing else of the
card beyond its `status`, `tier` and `depends_on` values, which the
extraction's `statement.md` header carried), `_proof.md`,
`evidence/_index.md` and `evidence/main.py` in that folder; the L30 row of
`collatz/standing.md`; the required input `tools/` at the same revision (the
reviewer read `tools/__init__.py`, `tools/constants.py`,
`tools/core/__init__.py`, `tools/core/maps.py`, `tools/core/words.py` and
`tools/core/harness.py`); `wiki/verification.md` and the Tiers section of
`wiki/anatomy.md`, with the exposure recorded below. The reviewer checked
the extraction's `_proof.md`, `evidence/main.py` and `evidence/_index.md`
byte-identical to `git show c4f6a0b77:<path>` and `tools/` free of any diff
against that revision, and the grader reproduced both commands. The
extraction carried no `premises/` folder, the statement's `depends_on` being
`[]`. The extraction is not retained; the subject is
`git show c4f6a0b77:<path>`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran ten attacks (attack 10 being seven planted controls) and
returned **refutation-failed** on the whole statement. By hand: the passage
from the level-k Terras bijections to the homeomorphism Q (well-definedness,
injectivity and coherence at every level, then the residue tower); the
C-time gluing pi = psi o Q by induction on the T-step index with
c(i) = i + #{j < i : t_j = 1}; and the exact Markov arithmetic of (v), the
pairing bound (2/3)(1/2)^floor((m-1)/2), the sharp maximum
(2/3)(1/2)^floor(m/2) at alternating words, stationarity, shift invariance
and Kolmogorov consistency. By machine (`independent_leg.py`, standard
library only, exact integers and Fractions, no `tools` import; 18 checks in
eight legs A to H): the inverse Terras map built by backward recursion on the
word and checked forward for every word of length <= 16, with tower
coherence at length 12; backward preimage enumeration of C mod 2^(k+1) for
k <= 12 with the explicit 2-adic points -1/3 (the odd preimage of 0) and 1/3
(the odd preimage of 2); golden-mean counting by transfer matrix and the
binomial identity for L <= 40; the itinerary identity pi = psi o Q on every
residue class mod 2^k for k <= 14, which covers negative and non-integer
2-adic points at finite precision, and exactly on n in [-3000, -1] for 100
T-steps; a closed form for nu on residue classes,
nu(r + 2^k Z_2) = (4/3)2^-k for even r and (2/3)2^-k for odd r, checked
against the Markov ledger for k <= 12 with the Perron-Frobenius equation,
nu(odds) = 1/3 and C-invariance on every class for k <= 10; the cylinder
maxima by dynamic programming for m <= 24; the Haar defect 3/2 and 1/2 by
explicit preimage balls for j <= 10 with T-invariance of Haar on every ball;
and a periodic-point census, #Fix(C^n) = Lucas(n) for n <= 12, solved
exactly in Q intersect Z_2 (the 4-cycle 4/5 -> 2/5 -> 1/5 -> 8/5 among the
points). The author evidence was rerun in both modes (exit 0, 7 checks) and
seven controls were planted on it, every one caught. Four findings, none a
counterexample or an unproved load-bearing step: the phrase "nu is the
natural C-reference measure and the natural odd-step frequency for C is
1/3, not 1/2" in (v) uses the interpretive word "natural", the provable
content being nu(odds) = 1/3, and the pointwise reading is forbidden by the
next sentence and the Scope paragraph, so this is a wording note under the
2-adic conjugacy item, not a leak (Finding 1, minor); the statement asserts
that Haar is T-invariant while the proof page derives only the C-defect,
T-invariance following in one line from (ii) (Haar = (Q^-1)_* Bernoulli,
Bernoulli sigma-invariant, Q o T = sigma o Q) or directly from
T^-1(B) = 2B union (2B - 1)/3, two disjoint balls of half mass, verified on
every ball j <= 10 (Finding 2, minor); the author evidence checks the
nonatomicity bound mu[w] <= (1/2)^floor(m/2), weaker than the proof's
pairing bound (2/3)(1/2)^floor((m-1)/2) and its parenthetical sharp maximum
(2/3)(1/2)^floor(m/2), and exercises neither on-page bound nor the
attained-at-alternating-words claim, all three checked exactly by the
reviewer's leg F and holding (Finding 3, note); the `tools` maps raise on
n <= 0, so the author's Terras and itinerary legs touch only positive
integers while the claim is about Z_2, and the well-definedness probe is a
sparse sample at k = 14 only, the proofs being algebraic over Z_2 and the
reviewer's legs covering every residue class mod 2^k for k <= 14 and
explicit non-integer points (Finding 4, note). The grader (separately
spawned fresh-context session, Claude Fable 5.1, distinct from author and
reviewer; `grade.md`) found every contract part present, reproduced the
reviewer's git checks, applied the content test to the report against the
card body it read in full, re-derived the C-time gluing and the closed form
of (v) with its C-invariance by hand, checked them by a third route (exact
rational 2-adic points p/q with q odd: 411 points for 60 T-steps, every
class for k <= 10) together with the preimage structure at rational points,
both cylinder bounds for m <= 18, the Haar defect and T-invariance for
j <= 8 and the level-k bijection for k <= 14, reran the author evidence in
both modes and the reviewer's leg, inspected all seven mutant diffs and
reran two, corrected one range in Finding 3 (the evidence bound follows from
the pairing bound exactly for odd m, not for all m >= 2, and from the sharp
maximum for all m; the finding's substance stands), and graded the report
**PASS**, verdict **refutation-failed** confirmed: the tier-1 acceptance of
L30 at `c4f6a0b77`. No Lean declaration is named, so tier 2 is not in
question.

**Independence.** Fresh context on both sides: the reviewer read only the
extraction folder, the six `tools/` files and the law pages, opened no card,
ledger, research page, `evidence/verify/` folder, review or grade, ran no
tree search (its only `grep` was over `tools/`), received no messages and
delegated nothing; the grader was given only its grading assignment. One
read-set exposure is on record: beyond the assignment's named section of
`wiki/anatomy.md` ("Tiers"), the reviewer read that page's
"Collatz-specific" section and its heading list, two law sections and no
claim content. The reviewer disclosed the exposure in the report's Subject
and Independence sections; the grader ruled it **immaterial** by the content
test (nothing in the report could only have come from those sections, and
neither the direction of any attack nor the strength of the refutation
charge followed them), and this page and the card's Standing paragraph state
the exposure and the ruling. The grader also applied the content test to the
card body it read: the report's depths (k <= 16, 14 and 12; j <= 10;
m <= 24; n <= 12) and its distinct attacks (backward inverse Terras,
transfer-matrix counts, the closed-form Haar density of nu, the
Perron-Frobenius equation, the Lucas-number census) appear nowhere on the
card, while the sharp maximum and the C-time count are on the frozen proof
page, which was in the read set. The commissioning extraction's cut, as the
report records it: the card's `statement:` field, Conventions paragraph and
Scope paragraph, the last cut at its first blank line; the report records no
redaction inside them, and at `c4f6a0b77` those paragraphs carry no tier
remark. Nothing of the card's Standing or Roadmap reached the reviewer; the
subject's own tier did, through the one-line header of the extraction's
`statement.md` (status proved, tier 0, `depends_on` `[]`, the extraction's
copy of those three front-matter fields) and the L30 row of
`standing_rows.md` (proved, tier 0), both in the commissioned read set and
neither claim content; the report's Dependency standing read quotes the row.

**Dependency rows.** `depends_on: []`; the proof cites no claim id and the
evidence imports none; the report's part (e) confirms that every consumed
fact, (ii)'s classical full-shift conjugacy included, is proved on the page,
and the grader confirmed it by its own reading of the frozen proof. The
report read `standing_rows.md` at `c4f6a0b77`, which carried only the
subject's row: L30 proved, tier 0; the grader read the same row, and the
live ledger at this filing read the same before it, so the frozen and live
readings coincide and no dependency is pending. This filing sets L30's row
to tier 1 on this record. The acceptance is unconditional on any other
claim's standing.

**Standing.** The grade's acceptance is in force from this landing: L30
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no tier
of its own, and this filing supplies none. The proof consumes no claim as a
premise, so no premise's later standing can make this acceptance stale
under the standing rules.

**Reviewed bytes.** The `statement:` field with its Conventions and Scope
paragraphs, `_proof.md`, `evidence/_index.md` and `evidence/main.py` are the
reviewed bytes, and HEAD was `c4f6a0b77` at this filing, so
`git diff c4f6a0b77 HEAD -- collatz/theory/wall/foundations/L30_golden_mean_conjugacy`
was empty before it. This filing changes the card's `tier:` line, `updated:`
stamp and body (the Standing paragraph and the Roadmap item), adds the
`evidence/verify/` page and this folder; `evidence/_index.md` changes only
in its `evidence/verify/` link row (regenerated from that page's
description) and its `updated:` stamp. The statement field, `_proof.md` and
`evidence/main.py` are byte-identical to `c4f6a0b77`, and every reviewed
sentence of `evidence/_index.md` is unchanged, so the reviewed text is the
current text. The grade names two optional edits to reviewed bytes, the
one-line T-invariance deduction of Finding 2 and a tightening of the
"natural" wording of Finding 1; neither is made here, and when either is
made the card's standing line discloses it.

**Legs.** `independent_leg.py` is the reviewer's leg (standard library only:
`sys`, `fractions`, `itertools`, `math`; exact integers and Fractions; the
maps re-implemented, no `tools` import; it reads no files): 18 checks in
legs A to H as listed above, one `[ok]` line each, ending
`ALL REVIEWER CHECKS PASS`, exit 0. The seven planted controls under
`planted/` are copies of the frozen `evidence/main.py` with one deliberate
edit each, run in `--quick` mode with `tools` importable; the reviewer's
captured output of each is the `.out` file beside it, and each edit is
described on
[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/_index|the
planted/ page]]. The grader's checks (section 3 of the grade) were run from
the grader's own code, which was not delivered for filing; the grade records
what it checked and observed. From the repository root, with `W` this
folder:

```sh
W=collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77
uv run --no-sync python $W/independent_leg.py
uv run --no-sync python $W/planted/p1_stationary.py --quick
uv run --no-sync python collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/main.py --quick
uv run --no-sync python collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/main.py
```

`independent_leg.py` ends `ALL REVIEWER CHECKS PASS`, exit 0, in about 3 s;
each planted copy exits 1 and ends with a `FAILURES (<n> of 7 checks): ...`
line naming the failing leg or legs; the author evidence ends
`ALL CHECKS PASS (7 checks)`, exit 0, in about 0.1 s quick and 0.5 s full.
At this filing all of them ran from the repository root with the
repository's `.venv` (Python 3.12, `tools` resolved to the repository) and
exited with these codes and lines: the leg with 18 `[ok]` lines in 3.09 s,
the author evidence in 0.07 s quick and 0.44 s full, and every planted copy
with output byte-identical to its filed `.out`. The report records about
4.4 s for the leg and 0.157 s and 0.646 s for the author evidence; the grade
records 3.98 s and 0.148 s and 0.614 s.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`c4f6a0b77`, under the full report contract: restatement, a checklist with
every canonical mode, named pattern and the Collatz-specific item given a
verdict, three re-derived weakest steps, the strongest attack (the
closed-form density of nu on residue classes against the Markov ledger,
which agreed on every class) and the second (the Lucas-number periodic
census, a conjugacy invariant the author evidence does not test), the
dependency reading, and ten attacks with a runnable leg. The grade's PASS is
the tier-1 acceptance of the whole statement. The machine legs are finite
(the ranges above); the infinite statements, the homeomorphisms and the
measures on Sigma_GM and Z_2, rest on the re-derivations in the report's
part (c) and the grade's section 3, with the Kolmogorov extension taken as
the standard theorem, as the report's Limitations say. The review does not
certify the uniqueness or ergodicity statement that would make "natural"
precise in Finding 1, which the claim does not assert; the by-product that nu
and Haar are mutually absolutely continuous with density in [2/3, 4/3] is
reported, not certified. No Lean declaration is named.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the frozen-revision item names the review worktree neutrally, the
extraction-folder item describes the extraction ("a scratch folder not
filed") instead of locating it, and the code-location item names this folder
in place of the reviewer's scratch location, says the mutants are filed under
`planted/` and writes the repository root by role in the mutant launch line;
the author-evidence rerun command writes the repository root by role in both
lines and its lead-in says so in place of "verbatim from the assignment";
the Independence section's closing sentence names the reviewer's scratch
folder neutrally; and the two matrix expressions of attacks 3 and 8,
`[[1,1],[1,0]]^{L-1}` and `trace([[1,1],[1,0]]^n)`, are set as code spans
so that the wiki's link parser does not read their double brackets as a
link (display only; the reviewer's own heading is repeated as the page's
`title:`). Inside the grade, the Report graded item names
`report.md`, `independent_leg.py` and `planted/` in this folder, and
condition 1's parenthetical names the scratch-folder paths by role. No
mathematical sentence, count, finding, verdict or condition changed.
`independent_leg.py` and the fourteen files under `planted/` are
byte-identical to the reviewer's copies as reviewed and graded, checked at
this filing. Not retained: the extraction folder (the subject is
`git show c4f6a0b77:<path>`); no grader script was delivered. Reviewer and
grader are identified by role and model only.
