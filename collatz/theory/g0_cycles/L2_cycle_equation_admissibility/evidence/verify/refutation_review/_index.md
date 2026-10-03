---
name: theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L2 as of
  2026-09-18 from a frozen extraction: the reviewer's report (verdict
  refutation-failed; four findings, none a counterexample or an unproved
  load-bearing step) with an independent leg and seven planted controls,
  the grader's spot-check, and the separate grader's grade (PASS; tier 1
  asserted, the acceptance L2's tier 1 cites; tier 2 declined); both by
  fresh-context sessions named by role and model.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-10-03T00:56:27Z
---

# theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/_index|..]]

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/grade|grade]]: Grade of the L2 refutation-charge whole-claim review as of 2026-09-18
by a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks, reruns of the author evidence, the
reviewer's leg and the planted controls, and the grader's own
third-route re-derivations (matrix-product composite,
exchange argument for (c)); grade PASS, verdict refutation-failed
confirmed, tier 1 asserted with filing conditions; tier 2 declined.

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/grader_check.out|grader_check.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/grader_check.py|grader_check.py]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/independent_leg.out|independent_leg.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/independent_leg.py|independent_leg.py]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/mutations/_index|mutations/]]: The seven planted controls of the L2 review (report attack 11): one-line
edits of the frozen evidence/main.py as of 2026-09-18, each filed as a
unified diff with its rerun transcript at filing -- rho 1-indexed, the
(c) upper bound loosened, rotation to the maximum, reversed word in the
realizer scan, fixture check k >= 1 weakened to k >= 0, off-by-one in the
formal orbit formula, lower-sharpness set swapped; six fail the check the
report names and exit 1, the weakening stays green (Finding 3).

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L2 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): eleven attacks on the cycle
equation, its four consequences and the closing sentence, with an
independent leg (cycles by integer enumeration, extremizer sets by
bitmask enumeration, the realizer set equality) and seven planted
controls on the author evidence; four findings, none a counterexample
or an unproved load-bearing step; verdict refutation-failed.

***

**Subject.** L2 as of 2026-09-18, read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `collatz/theory/g0_cycles/L2_cycle_equation_admissibility/_index.md`
(status proved, tier 0, `depends_on: []`; the statement field carries its
conventions, the card having no Conventions paragraph), `_proof.md`,
`evidence/_index.md` and `evidence/main.py`; the row of L2 in
`collatz/standing.md` at that revision; `wiki/verification.md` in full and
the Tiers section of `wiki/anatomy.md`; and, under `tools/`, the package
`__init__` files, `tools/core/words.py`, `tools/core/harness.py` and
`tools/core/maps.py` (lines 1-140), read to run and audit the evidence
program. The extraction had no `premises/` folder, matching
`depends_on: []`. The scope is the whole statement field: the shortcut map
T on the nonzero integers, positions indexed from 0, the cycle equation,
consequences (a)-(d) and the closing necessary-condition sentence. The
grader read the same subject paths and the L2 standing row from a read-only
worktree of that revision together with the same two law pages, diffed the
extraction against them, looked up the rows of L3 and L5 in the ledger at
that revision, and grepped `tools/` for L2-specific content.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "Every statement sentence
and every load-bearing proof step was re-derived and attacked with
independent computation; no counterexample and no unsupported inference was
found." Eleven attacks: Lemma A and its induction step re-derived by hand
and cross-checked by two routes that share no code (the positional sum and
the affine composite started at 0); the cycle equation, (a) and (b) on
every rotation and on the 1x, 2x and 3x traversal periods of the four
T-cycles found by integer enumeration over 0 < |x| <= 100000 (least
elements 1, -1, -10, -136), with hand-checked instances; the 0-indexing of
positions against rho's exponents; the k = 0 case of (a), with T shown to
map nonzero integers to nonzero integers; (b) at both signs, with T shown
sign-preserving; (c) with both equality characterizations re-derived and
checked by bitmask enumeration of all 2^n words for n <= 14 and k = 0..n,
the argmin and argmax sets computed and shown equal to {all-first} and
{all-last}, the k = n and k = 0 edges included; (d), with the Z+ hypothesis
shown load-bearing by the negative cycles' even least elements -10 and
-136; the proof-page remark as a set equality between the nonzero integral
realizers of length-n words and the nonzero T^n-periodic points within the
(c)-bound, n <= 12 (47 realizer instances); the closing sentence's witness
(1, 1, 0) with realizer -5; an audit of the evidence program against its
docstring, rerun in both modes (17 checks, exit 0); and seven planted
one-line mutations of a copy of the harness, six caught by the check each
targets and the seventh (the fixture check `k >= 1` weakened to `k >= 0`)
staying green. Four findings, none a counterexample or an unproved
load-bearing step: the proof's (d) remark that the all-odd-steps-last
extremizer is excluded by q_1 = 0 needs n - k > 0, which (b) supplies but
the proof does not state (Finding 1, low, proof page; the statement field
asserts no non-attainment); the statement field uses "admissible position
set" without a definition, which its setup sentence and the proof's (c)
supply (Finding 2, low, wording); the `k = 0 degeneration` leg and the
fixture `k >= 1` part of the (a)+(b) leg cannot fail, being decoration
with respect to (a), which the analytic proof carries (Finding 3, low,
harness coverage); and the `main.py` link row of `evidence/_index.md`
carries the placeholder description "..." (Finding 4, cosmetic). Part (e):
`depends_on: []`, no premise consumed; L3 (cited in (b) "for the instance
checks") and L5 (a forward pointer inside the (e) caveat) classified from
the frozen bytes as pointers, not premises. The grader (separately spawned
fresh-context session, Claude Fable 5.1; `grade.md`) found every contract
part present and the independence record clean, diffed the extraction
against the worktree of the repository as it stood on 2026-09-18 (no
differences), reran the author evidence (17 checks, exit 0, both modes),
the reviewer's leg (nine checks, exit 0, 137 s) and the mutations m1, m2
and m5 (matching the report and confirming Finding 3), re-derived the
load-bearing steps by a third route (the affine composite as an explicit
integer matrix product on all 47 periodic (x, n) pairs with n <= 12 and |x|
<= 3000; an adjacent-swap exchange argument for (c) verified exhaustively
for n <= 11; (d) on the periodic points of T^n; the 2-adic descent;
`grader_check.py`, exit 0, 136 s), re-mapped the restatement clause by
clause against the frozen statement field, checked each of the four
findings, and confirmed the dependency classification; it recorded
**PASS**. Tier asserted: 1. Under the tier law and the verification
contract, this PASS on a refutation-charge whole-claim review with verdict
refutation-failed is the tier-1 acceptance of L2 as of 2026-09-18. Tier 2
declined: no whole-statement fidelity audit of `Collatz.L2.claim` was
commissioned or performed, and the grade says nothing about Lean fidelity.

**Independence.** The reviewer read the extraction, the two law pages and
the named `tools/` files and nothing else: not the card body beyond the
extracted statement field and standing row, any other card, research page,
`evidence/verify/` folder, review or grade, the Lean tree or the ledger; it
ran no tree search (its one `grep` was inside `tools/`, to locate the six
imported names); it received no messages and delegated nothing; the frozen
subject stayed unchanged (the extraction's listing before and after the
runs identical); it wrote only under a scratch folder outside the
repository. The grader ruled the `tools/` reading immaterial: `tools/` is
the shared package the frozen evidence program imports, a required input of
the evidence rather than excluded material, and a grep of `tools/` for
L2-specific content found none. Its content test found nothing in the
report that could only have come from excluded material: the Lean name
`Collatz.L2.claim` is in the supplied standing row, L3 and L5 appear in
`_proof.md`, the count of 47 realizers at length <= 12 is the `--quick`
output, and the negative even minima are computed. Independence is met.

**Dependency rows.** As of 2026-09-18 (the reviewer's and the grader's
reading) `collatz/standing.md` read L2 proved, tier 0, `Collatz.L2.claim`;
`depends_on: []`; the extraction held no premise rows. The two claims the
proof names, L3 (proved, tier 2, `Collatz.L3.claim`) and L5 (proved,
tier 0), are pointers, not consumed premises: (b)'s proof is complete
without L3, which it cites only for the instance checks of the negative
cycles, and L5 is named inside the (e) caveat paragraph, which asserts
nothing; so no tier-0 load-bearing citation exists and part (e) is
satisfied without condition on either row. The live table at this filing
reads L3 and L5 the same, with no stale mark on either (the table's stale
rows are L302 and L303); the ledger regenerated at this landing moves L2's
own row to tier 1.

**Standing.** The grade's PASS is the tier-1 acceptance in force,
self-contained: it is conditioned on no other claim's tier.
At this filing
`collatz/theory/g0_cycles/L2_cycle_equation_admissibility/_proof.md`,
`evidence/_index.md` and `evidence/main.py` were byte-identical to their
text of 2026-09-18, and the card's `statement:` field is byte-identical to
its text of that date (the card's front matter differs in `tier:` and
`updated:`, its body from Standing onward; `evidence/_index.md` differs at
the landing only by its generated `verify/` link row and `updated:` stamp;
the statement field is the subject, the body is not); on 2026-10-02
`_proof.md`, `evidence/main.py` and the statement field were still
byte-identical to that text. The report's and the
grade's mathematical content is unchanged; the filing edits are the path
maintenance disclosed below. The acceptance is recorded here at filing by
the integrator, distinct from the author, the reviewer and the grader,
against the ledger regenerated at this landing; the author records nothing.
The card records tier 1 citing `grade.md`, asserts no tier of its own, and
this filing supplies none. The grade's four conditions are met as follows:
the reviewer's leg, the seven mutations, the report and the grade are filed
here, the grader's spot-check beside them, identified by date (2026-09-18)
and the paths above (condition 1); the card names the reviewer
and the grader by role and model only and writes the verdict word in full
(condition 2); no reviewed byte was changed, and the card's standing line
says the current text is the reviewed text, with Findings 1-4 recorded as
open Roadmap items and applied nowhere (condition 3); tier 2 stays open on
the card (condition 4).

**Legs.** `independent_leg.py` is the reviewer's independent leg: nine
checks in six sections, exact integer and `Fraction` arithmetic, standard
library only, no file read or written. A, the four T-cycles found by
integer enumeration over 0 < |x| <= 100000 and, on every rotation and the
1x, 2x and 3x traversal periods, the cycle equation with rho by the
positional sum and by the affine composite from 0, (a) and (b); B, (c) by
bitmask enumeration of all 2^n words for n <= 14 and k = 0..n with the
extremizer sets shown unique; C, the factorization identity to k = 400 and
as a polynomial identity on other (a, b) pairs; D, (d) on every positive
cycle found, k < n and the upper bound strict, with the negative cycles'
even least elements as the scoping witnesses; E, the remark as a set
equality for n <= 12; F, the k = 0 edge of (a). `grader_check.py` is the
grader's third route: seven checks (the cycle equation with (a) and (b) on
the 47 periodic (x, n) pairs, n <= 12, |x| <= 3000, by matrix product; the
exchange argument and closed forms of (c) for n <= 11; (d) on the positive
cycles with an element <= 10^5 and the negative even minima; the (1, 1, 0)
witness; the remark to n <= 10; the k < n premise of Finding 1). Each runs
from anywhere by path; from the repository root:

```sh
python3 collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/independent_leg.py
python3 collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/grader_check.py
```

Each prints one `[ok]` line per check and ends `ALL INDEPENDENT CHECKS
PASS` (nine checks) or `GRADER SPOT-CHECKS PASS` (seven), exit 0; a failed
check prints `[FAIL]` and the leg exits 1 (`independent_leg.py` also prints
a `FAILURES:` line). At this filing both ran from these paths, under the
repository's Python 3.12 and under the system `python3`, and exited 0, in
about 140 s and 135 s; `independent_leg.out` and
`grader_check.out` are the transcripts of those reruns at filing (the
reviewer's and the grader's own transcripts were not supplied with the
record; the report and the grade record the same nine and seven `[ok]`
lines by their counts and exit codes). The author evidence ran at this
filing in both modes from the repository root
(`uv run --no-sync python collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/main.py`,
with and without `--quick`) and ended `ALL CHECKS PASS (17 checks)`,
exit 0. The seven planted controls (report attack 11) are filed under
`mutations/` as unified diffs against the frozen `evidence/main.py` with
the transcripts of their reruns at this filing; `mutations/_index.md` gives
the reconstruction line and the check each control makes fail.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18 under
the full contract, on a read set that excluded the card body, every
research page, every prior report and grade and every `evidence/verify/`
folder (this card had none). The Lean declaration `Collatz.L2.claim` named
in the standing row was outside the review's read set: no fidelity judgment
is made, and tier 2 needs a separate whole-statement fidelity audit under
the contract with the non-author clean-checkout Lean gate at promotion.
L3's and L5's proofs are not reviewed here; neither is consumed. The
computations are finite (cycles enumerated for 0 < |x| <= 100000, (c) for
n <= 14, the remark's set equality for n <= 12) and the general case rests
on the re-derived proofs. The review's Findings 1, 2 and 4 are recorded on
the card's Roadmap as open repairs and not applied; any edit to the
statement field moves the bytes off this reviewed subject and is a new
subject needing its own review.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the grader's
texts with wiki front matter prepended. Inside the report, paths outside the
repository change and one filing pointer is added, nothing else: the review
worktree and the extraction folder are named neutrally ("a read-only worktree of
the repository as it stood on that date"; "the frozen extraction of L2 as of
2026-09-18"), the code-location item names `independent_leg.py` beside the
report in place of the scratch code folder and, for the mutations, says "scratch
copies of the harness at review time" in place of their scratch folder and adds
that they are filed as unified diffs under `mutations/` beside the report, the
two rerun lines name the frozen worktree's root and its `tools/` in place of
their paths, and the independence section and the independence facts say "a
scratch folder outside the repository" in place of the scratch folder the review
wrote to; the limitation calling the leg scratch describes review time and
stands. Inside the grade, the report-graded item names the filed `report.md` by
repository path, the author-evidence rerun paragraph names the frozen worktree's
root in place of its path, the independence paragraph names the scratch folder
neutrally, and the reviewer's leg and the grader's script are named without
their scratch-folder prefixes in the rerun and re-derivation paragraphs; the
grader's first condition still names the scratch layout it instructed the
integrator to copy from, and is met as this page describes. No mathematical
sentence, count, finding, verdict or condition changed. `independent_leg.py` and
`grader_check.py` contained no machine-local path and are filed unchanged. The
planted controls are filed as diffs of the reviewer's copies against the frozen
evidence rather than as full copies of the harness; each diff was checked at
this filing to reconstruct the reviewer's copy byte for byte; the report's
code-location item says so, and the report otherwise describes them as the
reviewer ran them, as copies of the harness. The transcripts filed beside the
legs and the controls are the reruns at this filing, as the Legs paragraph says.
Reviewer and grader are identified by role and model only.
