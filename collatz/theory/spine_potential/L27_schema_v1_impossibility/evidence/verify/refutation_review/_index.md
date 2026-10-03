---
name: theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L27 on 2026-09-18: the
  reviewer's report (verdict refutation-failed; five findings, none
  load-bearing) with its attacks and seven planted controls filed as
  diffs, and the separate grader's grade (PASS; tier 1 in force while L26
  stands at tier at least 1 with no stale mark; tier 2 declined; the
  reviewer's one disclosed automated notice ruled immaterial) with its
  checks; both by fresh-context sessions named by role and model; the
  record L27's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-10-03T01:54:24Z
---

# theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/_index|..]]

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/attacks.py|attacks.py]]: ...

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/controls/_index|controls/]]: The seven planted controls of the L27 review (report attack 13), each a
one-line edit of the frozen evidence/main.py as of 2026-09-18 filed as
a unified diff: the (D2) drop planted as m - 2, rho_L planted as
3^L - 2^L + 1, the (i) threshold lowered by one, the (C4) coefficient's
sign flipped, the window guard weakened to v > d, the endpoint residue
propagated as 3r - 1, and the end residue shifted before the gauge
lookup; six exit 1 and the window-guard mutation hangs, every touched
leg failing.

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/grade|grade]]: Grade of the L27 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, a materiality ruling (immaterial) on the reviewer's one
disclosed automated notice, re-derivation of (D2)/(D3), the forced class
and the (i) threshold, reruns of the evidence, attacks and controls, and
the grader's own checks; grade PASS; tier 1 asserted as of 2026-09-18,
in force while L26 stands at tier at least 1 with no stale mark; tier 2
declined.

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/planted_controls.py|planted_controls.py]]: ...

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L27 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): thirteen attacks including
re-derivation of (D2)/(D3) and the part (ii) forcing chain, an
exhaustive pointwise check of (i) at six rational alphas and five
gauges, random-partition and avoidance certificate searches, the
alpha = 1 reading of L26's (C4), the evidence rerun and seven planted
controls; five findings, none load-bearing; verdict refutation-failed.

***

**Subject.** L27 as of 2026-09-18T14:25:53Z, read by the reviewer from a
frozen extraction of these paths, so that the card file was not opened: the
`statement:` field of
`collatz/theory/spine_potential/L27_schema_v1_impossibility/_index.md` (with
`depends_on: ['L26']`) together with the card's scope paragraph "What is
killed, exactly" (the card has no Conventions paragraph), `_proof.md`,
`evidence/_index.md` and `evidence/main.py`; the `statement:` field of the
declared premise
`collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md` and, as
undeclared proof-cited rows supplied by the preparer, the `statement:`
fields of
`collatz/theory/spine_potential/L25_reaching_one_equivalence/_index.md` and
`collatz/theory/spine_potential/L28_excursion_obstruction_105/_index.md`;
the L25, L26 and L28 rows of `collatz/standing.md` at that revision;
`wiki/verification.md` in full and the Tiers section of `wiki/anatomy.md`;
and the five `tools/` modules `evidence/main.py` imports
(`tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`,
`tools/core/maps.py`, `tools/core/dyadic.py`), the law pages and the modules
read in a read-only worktree of the revision. Excluded from the read set and
not opened: this card's body beyond the statement field and the scope
paragraph (Significance, How to verify, Standing, Area frame, Roadmap,
Research) and its front-matter status and tier (the `statement.md` header
recorded `depends_on: ['L26']` only), every other card including
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]]
(so the exact wording of (B1)/(B2) was unknown to the reviewer), every
research page, every `evidence/verify/` folder (this card had none), every
review and grade, the rest of `wiki/anatomy.md`, the live ledger and every
Lean file; no tree search was run. The grader read the same subject from a
read-only worktree of the repository as it stood on 2026-09-18T14:25:53Z,
the card body and L26's proof page included, together with the live ledger
at the main checkout as it stood on 2026-09-18T19:46:23Z
(`collatz/standing.md`), the report and the reviewer's code, and confirmed
the extraction is the frozen subject: `_proof.md`, `evidence/main.py` and
`evidence/_index.md` identical to the worktree files, the extracted
statement field, `depends_on` and scope paragraph verbatim; assignment
defect: none (L24 is not cited; the L25, L26 and L28 rows were all
supplied). The extraction is not retained; the subject is the named paths as
they stood on 2026-09-18T14:25:53Z.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "No real defect survives:
every load-bearing step of (i) and (ii) re-derives, the statement's edge
cases (tau = 0, tau = 1, L = m - 1, depth-1 classes, tau > d*, d larger
than L + tau in the inhabitation clause) hold, the author evidence reruns
green in both modes with teeth demonstrated by planted controls, and the
cited premise L26 stands at tier 1 in the frozen standing rows. The
findings are minor and none is load-bearing." Thirteen attacks (1 to 13):
(D2) re-derived at its m = 2 boundary and checked exhaustively for odd
n < 2^18 with a different trailing-ones primitive (t(n) = v2(n + 1)), the
m = 1 case confirmed as exactly the excluded one; (D3)'s affine form
re-derived and verified by direct integer arithmetic (2^L Syr^L(n) -
3^L n = 3^L - 2^L on 40 members for each L <= 12) with block d of the
class -1 mod 2^d shown not class-determined; part (i) checked exhaustively
for odd n < 2^16, tau <= 5, L <= 8 (95,880 triples) at six rational alphas
and five gauges by exact cross-multiplication, with the informational
observation that one step below the threshold a bribed gauge defeats the
increase, so the hypothesis is exactly what the proof needs; the
inhabitation clause checked with witnesses above 2^40 for d <= 24; the real
alpha remark read step by step; the forced class of part (ii) re-derived
with its depth-1 and tau > d* loopholes closed; 400 random refinement-tree
partitions (depth <= 11) with random and biased gauges, none certified,
the holder of 2^{d*+1} - 1 always -1 mod 2^d with every admissible K
negative; an avoidance search splitting only the all-ones holder for 14
rounds, never certified; gauges bribed by 10^9 and 10^-9 at the all-ones
residue; L26's threshold N_c confirmed as the exact alpha = 1 decrease
threshold member by member on 300 random good classes; the mirror and
search-redirect legs read against the statement and found to bear no load;
the L28 citation confirmed to enter no step of (i) or (ii), its arithmetic
checked (105 -> 79 -> 119 -> 179 -> 269 -> 101, valuations (2, 1, 1, 1,
3)); and the author evidence rerun in both modes (exit 0, 13 checks) with
seven planted controls on copies of the harness, every touched leg failing.
Five findings, none load-bearing: (1) the part (ii) parenthetical on
`_proof.md` ("the straddle remark of L28 shows it genuinely survives")
cites tier-0 L28, whose `depends_on` lists L27, in a non-kill disclaimer
that is not a proof step (minor); (2) L25 is cited for conventions only and
is absent from `depends_on`, terminology use not being an (e) citation
(minor); (3) the scope paragraph's first sentence says "all weightings
n^alpha" are killed under every finite adaptive-class certificate although
the frozen subject defines no certificate notion for alpha != 1, the next
sentence supplying the qualifier under which it is supported (minor,
phrasing); (4) `evidence/_index.md` describes `main.py` with the literal
placeholder "..." (minor, cosmetic); (5) the author's `determined_window`
relies on its `v >= d` guard for termination, control C5 looping forever
while the unmodified program terminates in both modes (observation, not a
defect). The grader (separately spawned fresh-context session, Claude
Fable 5.1, distinct from author and reviewer; `grade.md`) found every
contract part present and identifiable, checked independence (below),
confirmed the extraction against the worktree, re-derived by hand
(D2)/(D3) with the exactness of the d - 1 window, the forced class of part
(ii) and the threshold of part (i), confirmed the alpha = 1 reading of
(C4) against L26's N_c, compared the reviewer's blind re-derivation of
(B1)/(B2) with L26's proof page (it agrees), reran the author evidence in
both modes, the reviewer's attacks (exit 0, 16 checks) and the seven
controls with the report's outcomes, agreed with each finding's severity,
looked for defects the review did not cover (the tau = 0 and tau = 1 cases,
the depth-1 partition, the well-definedness and parity of the end residue,
consistency with L26's own filed emptiness argument) and found none, and
ran its own exact-arithmetic checks (`grader_checks.py`: (D2) for every odd
n < 2^20 by a string primitive, the affine identity for L <= 15, 300 random
prefix-code partitions with 2,336 classes and member-sampled windows, (C2)
at depth 1, and the threshold on 171 good (class, L) pairs). Grade
**PASS**. Tier asserted: **1** for the whole statement field of L27 as of
2026-09-18T14:25:53Z; the grade is the tier-1 acceptance under
`wiki/verification.md` (a PASS grade on a refutation-charge whole-claim
review whose verdict is refutation-failed), and the card records the tier
citing it and asserts none of its own. Tier 2 declined: no Lean declaration
for L27 exists in the tree (the standing row's `lean` column is empty), so
no kernel proof and no fidelity audit are in question.

**Independence.** From the report's own independence section: the reviewer
is a fresh-context session given only its assignment, with no authorship of
or prior contact with L27, L26, L25 or L28; it read the eight extraction
files, the two law pages and the five `tools/` modules and nothing else (the
only worktree commands were `git rev-parse HEAD`, `git status --short` and
prints of the named files; no `grep` or `find` outside the extraction
folder); no card, research page, `evidence/verify/` folder, review, grade or
ledger was opened; no messages were received or sent and nothing was
delegated; the frozen subject stayed unchanged (the worktree resolves to the
revision with a clean status and the extraction files are what was read);
all writing was confined to a scratch folder outside the repository. The
preparer's removals from the reviewer's subject, disclosed as independence
facts: the card body beyond the statement field and the scope paragraph; the
card's own status and tier, removed from the header of `statement.md` (which
recorded `depends_on: ['L26']` only); the card's own row, removed from
`standing_rows.md` (which kept the L26, L25 and L28 rows); every other card
including L26's proof page; every research page; every review and grade; and
the live ledger. `evidence/_index.md` was supplied whole, the card having
had no `verify/` row; the L25 and L28 statement fields were added as
undeclared proof-cited rows, the L28 file's header recording that L28 lists
L27 as a premise. Exposure: one, disclosed by the reviewer -- an automated
notice about the reviewer's own background process (the exit of the killed
control C5) reached the reviewer's context. The grader's materiality ruling:
**immaterial**, by the content test: the notice carried no mathematical
content, nothing in the report could have come from it, and the attack
directions are those of the reviewer's own script, written before the
controls ran. The grader's content test on the whole report: every statement
traces to the extraction or to the reviewer's own derivations (the card path
from the proof page's parent link, the L28 premise fact from the preparer's
header, the (B1)/(B2) algebra re-derived rather than quoted); the `tools/`
modules were tested for L27-specific content and hold none beyond a comment
about trailing zero bits. The grader is distinct from the author and from
the reviewer, was given only its grading assignment, delegated nothing and
received no messages; no reconciliation reached the review before its
verdict. Independence stands.

**Dependency rows.** `depends_on` is `[L26]`. The frozen proof cites three
claims: [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] for
the certificate conditions (C1)-(C5) consumed by part (ii) and the block
algebra (B1)/(B2) used in (D3) and (ii), load-bearing for (ii);
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] for the
conventions Syr, v, C and T only, terminology and not an (e) citation; and
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] in the
scope remark inside part (ii)'s parenthetical that history-dependent
window selection survives, consumed by no step of (i) or (ii) and not an
(e) citation, so that L28's own `depends_on` row naming L27 makes no
circularity in any load-bearing step. The report read the L25, L26 and L28
rows of `collatz/standing.md` as of 2026-09-18T14:25:53Z from the
extraction: L26 proved, tier 1, `Collatz.L26.claim`; L25 proved, tier 1,
`Collatz.L25.claim`; L28 proved, tier 0, no Lean declaration; no stale mark
on any; the reviewer could not read the live ledger and reported the
frozen reading with the prospective reading that (e) is satisfied if L26's
standing is unchanged. The grader applied the live reading at the main
checkout as it stood on 2026-09-18T19:46:23Z: L24 proved, tier 1; L25
proved, tier 1; L26 proved, tier 1; no stale mark on any of their cards;
L26's own acceptance is conditioned on L24 and L25 standing at tier at
least 1 with no stale mark, which both do; the sole load-bearing premise
L26 satisfies (e), and the frozen, prospective and live readings coincide.
At this filing the rows read the same: L24, L25 and L26 proved at tier 1
with no stale mark, L28 proved at tier 0, and the L27 folder and `tools/`
unchanged since 2026-09-18T14:25:53Z before this filing. The four rows
moved to tier 1 in the order L24 and L25 (subject 2026-09-18T09:03:29Z,
records under their own `evidence/verify/`), L26 (subject
2026-09-18T12:20:51Z), then L27 (subject 2026-09-18T14:25:53Z, this
record); this filing sets L27's row to tier 1 on this record, and the
ledger regenerated at this landing reads the row so.

**Standing and condition.** The grade's acceptance is in force from this
landing: L27 stands at tier 1 citing `grade.md` and `report.md` and asserts
no tier of its own; the acceptance is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader, and the
author records nothing. The grade's second condition governs
(`wiki/verification.md`: an accepted review is read at its filing, and a
grade written conditional on a premise's tier is governed by its
condition): the acceptance is in force while
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] stands at
tier at least 1 with no stale mark in the live ledger, which under L26's
filed acceptance requires
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] and
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] to do
so. Should L26 later read tier 0 or carry a stale mark for any reason, the
same condition takes the acceptance out of force and the card says so;
should L26 be refuted or return to open, L27 also becomes stale under the
standing rules. The grade's card conditions are met on the card: its
Standing paragraph cites this grade and the report, records tier 1 as the
grade's acceptance without asserting a tier of its own, names the reviewer
and the grader by role and model, states the one disclosed exposure and
the ruling on it, discloses that L25 and L28 are proof-cited but
undeclared and why neither bears load, records the premise order, and
closes the Roadmap's Tier 1 item; the card's sentence describing an
earlier unretained review is kept as history pinned to 2026-09-18T14:25:53Z
and is not attributed to this record. The card's verifier-quotation
sentences were checked against the report's verdict (refutation-failed) and
this grade (PASS; tier 1 asserted under the premise condition; tier 2
declined).

**Reviewed bytes and the findings.** The acceptance applies to the
`statement:` field with its scope paragraph, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z, which are the current text: the L27 folder and
`tools/` were unchanged since that date before this filing, and this filing
changes the card's `tier:` line, `updated:` stamp and body (the Standing
paragraph and the Roadmap), adds `evidence/verify/_index.md` and this
folder, and lets the wiki regenerate the `verify/` row and `updated:` stamp
of `evidence/_index.md` from the verify page's desc; no reviewed byte
changed, so the reviewed text is the current text. None of the findings is
applied. Finding 1 invites removing or rewording the L28 parenthetical on
`_proof.md`, Finding 3 rewording the scope paragraph's first sentence, each
an edit to a reviewed byte to be disclosed on the card's standing line when
made. Finding 2 concerns the convention citation of L25 without a
`depends_on` row; under the contract terminology use is not an (e)
citation, and no `depends_on` change is made at this filing. Finding 4's
"..." is the wiki's generated index link row for `main.py`, the placeholder
it writes for a file with no page of its own, so the row is a generated
view and is not hand-edited. Finding 5 is an observation about the harness
and asks no repair. The four non-blocking items are open Roadmap items on
the card.

**Legs.** Filed unchanged except as the Filing edits below say, exact
integer and rational arithmetic throughout. `attacks.py` is the reviewer's
leg, standard library only with no `tools` import, by routes that
deliberately differ from `evidence/main.py`: trailing ones as v2(n + 1),
an inline Syracuse step, the affine form verified by direct integer
arithmetic, random refinement-tree partitions and an avoidance search in
place of the author's greedy refinement, gauges biased both ways at the
all-ones residue, and L26's N_c re-derived from Phi = n gamma; seeded
20260918; prints one `[ok]` or `[FAIL]` line per check and `ALL ATTACKS
FAILED TO REFUTE (every check passed)`, exit 0 iff every check passes (16
checks). `planted_controls.py` is the reviewer's generator and runner of
the seven planted controls and the unmodified control C0: it takes the
frozen `evidence/main.py`, applies one textual edit per control, runs each
copy with `--quick` under a 60-second timeout, prints the copy's `FAIL`
and verdict lines with its exit code, and ends with a per-control summary;
the copies it produced are filed as unified diffs on
[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/controls/_index|the
controls/ page]], which gives the per-control reconstruction line and each
outcome. `grader_checks.py` is the grader's own check, seeded 7, with
primitives different from both the author's and the reviewer's (trailing
ones by string stripping, class-determined windows by member sampling,
partitions as random complete prefix codes): (D2) for every odd n < 2^20
and the (D3) affine identity for L <= 15; the forced class on 300 random
partitions; (C2) at depth 1; and the alpha = 1 threshold on the good
(class, L) pairs it draws; prints one line per check and `ALL GRADER
CHECKS PASS`, exit 0 iff every check passes. The author evidence imports
the repository's `tools` package, so it runs with `PYTHONPATH` at the
repository root (or under the repository's `.venv`). From the repository
root:

```sh
R=collatz/theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review
python3 $R/attacks.py
python3 $R/grader_checks.py
python3 $R/planted_controls.py
PYTHONPATH=. python3 collatz/theory/spine_potential/L27_schema_v1_impossibility/evidence/main.py --quick
PYTHONPATH=. python3 collatz/theory/spine_potential/L27_schema_v1_impossibility/evidence/main.py
```

`planted_controls.py` derives the repository root from its own location,
copies the frozen source (the card's `evidence/main.py`, byte-identical to
its text of 2026-09-18T14:25:53Z), writes the copies to a temporary
directory (or to `$W` when that variable is set) and runs each with
`PYTHONPATH` at the repository root; its fifth control hangs
by design and is stopped by the script's own timeout, so the whole run
takes about a minute. At this filing `attacks.py` ran from this path with
Python 3.13 and exited 0 in about 7 s with all 16 checks passing and the
report's figures (95,880 triples; 400 partitions; 14 avoidance rounds);
`grader_checks.py` exited 0 in under a second with the grade's figures
(2,336 classes; 171 good pairs); the author evidence ran in both modes and
ended `ALL CHECKS PASS (13 checks)`, exit 0, in 0.2 s (`--quick`) and about
5 s of processor time (full); and `planted_controls.py` reported C0 exit 0,
C1, C2, C3, C4, C6 and C7 exit 1 with the legs the report names failing
(C6 by its `KeyError: 0` crash), and C5 stopped by the 60-second timeout,
its seven copies byte-identical to the reconstructions from the filed
diffs.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement field with its scope paragraph, the proof and the
author evidence as of 2026-09-18T14:25:53Z under the full contract, on a
read set that excluded the card body, every other card including L26's
proof page, the research pages, every review and grade and
`evidence/verify/`: restatement, a checklist with every canonical mode and
named pattern given a verdict, three re-derived weakest steps ((D2), the
forced class, the (i) threshold), the strongest attack (a certificate
search over random partitions and an avoidance strategy, blocked
structurally at (C4) on the all-ones holder), the dependency reading, and
thirteen attacks with a runnable independent leg. The grade's PASS is the
tier-1 acceptance of the whole statement field: part (i) pointwise for
every real alpha > 0 with its inhabitation clause, and part (ii), the
emptiness of L26's (C1)-(C4) certificate class at alpha = 1. Part (i) for
irrational alpha is warranted by the reasoning the proof page gives
(x^alpha > 1 for real x > 1 and alpha > 0), the machine checks being
rational instances; the finite searches exhibit the mechanism on samples,
and the symbolic argument, not the search, covers all partitions. The
record does not review L26's proof (its tier rests on its own record),
does not certify L28 (tier 0 and not load-bearing here), and asserts
nothing on kernel grounds, no Lean declaration for L27 existing. The
computations are cross-checks of algebraic facts derived by hand, not the
warrant for them.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's
Subject block, the frozen-subject item names the review worktree
neutrally ("a read-only worktree of the repository as it stood on that
date") in place of its path, the extraction-folder item names the
extraction neutrally ("a scratch folder outside the repository, not
filed") in place of its path, the reviewer-code item names `attacks.py`
and `planted_controls.py` beside the report in place of their scratch
paths and says the mutated copies are filed under `controls/` as unified
diffs, and the author rerun line's worktree path is replaced by the
placeholder `<worktree>`, glossed on the next line (the `<extraction>`
placeholder is the reviewer's own); the closing sentence of the
Independence facts section names the scratch folder neutrally in place of
its path. Inside the grade, the report-graded item names `report.md`
beside the grade in place of its scratch path, the subject item names the
worktree neutrally, the grader-materials item names `grader_checks.py`
beside the grade in place of its scratch path, and the Reruns paragraph's
`PYTHONPATH` value is described as that worktree's root in place of its
path; in section 3 one wrapped line is rejoined so that the hyphenated
word "eventual-decrease" is not split across lines, no word changing. No
mathematical sentence, count, finding, verdict or condition changed. In
`planted_controls.py` the module docstring is extended by a paragraph on
the filed form and the three path constants are replaced: the repository
root is taken from the file's own location, the source is the frozen
evidence of 2026-09-18T14:25:53Z (read from the history at filing; since
2026-10-02 read from the card's `evidence/main.py`, byte-identical to it),
the mutated copies go to a temporary directory unless `$W` is set, and
`PYTHONPATH` for each copy is the repository root, so that the copies
import the repository's own `tools` package in place of the read-only
worktree's; the control list with its anchors, the run loop, the 60-second
timeout and the summary are unchanged. The mutated copies the reviewer ran
are filed as the unified diff of each against `evidence/main.py` as it
stood on 2026-09-18T14:25:53Z, produced at filing, each a one-line change,
rather than as full copies of the harness; the report and the grade
describe them as the reviewer ran them, as copies. `attacks.py` and
`grader_checks.py` contained no machine-local path and
are filed unchanged. Not retained: the extraction folder, the mutated
copies and the grader's working copies. Reviewer and grader are identified
by role and model only.
