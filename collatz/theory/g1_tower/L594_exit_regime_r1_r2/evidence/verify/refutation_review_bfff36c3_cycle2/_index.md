---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2
desc: |
  Second independent refutation-charge review of L594 at subject
  revision bfff36c3 on a tightened read set: the reviewer's report
  (verdict refutation-failed) with its two runnable legs
  recount_c_map.py and math_checks.py, the separate grader's grade
  (PASS, tier 1 asserted for R-1 outright and R-2 as the explicit
  conditional on L579(iv)), both by fresh-context sessions identified
  by role and model, the run sheet, and the dependency rows read at
  filing.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-18T06:03:08Z
---

# theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/_index|..]]

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/README|README]]: Run sheet for the second-cycle L594 legs: the exact rerun lines from the repository root, the expected output lines, the structural disjointness of the census recount from the author's probe, and the planted controls that make the checks fail.

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/grade|grade]]: Grade of the second-cycle L594 review by a separately spawned fresh-context session (Claude Fable 5.1): contract complete, the isolation rulings, the grader's own re-derivation and reruns; grade PASS, tier 1 asserted for L594 at bfff36c3 (R-1 outright, R-2 as the explicit conditional on L579(iv)) with filing conditions.

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/math_checks.py|math_checks.py]]: ...

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/recount_c_map.py|recount_c_map.py]]: ...

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/report|report]]: Second-cycle refutation-charge whole-claim review of L594 at revision bfff36c3 by a fresh-context session (Claude Fable 5.1) on a tightened read set: THEOREM U and R-1 re-derived, R-2's bracket and tail argument, the census recounted along the 3n+1 map, four planted controls; verdict refutation-failed.

***

**Subject.** L594 at revision `bfff36c3`
(`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from a read-only
worktree at that commit. Paths reviewed: lines 1-48 of
`collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` (the front
matter through the end of the `statement:` field, extracted so the card
body was not read), `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
`evidence/bar_currency_witness.py`, `evidence/exit_price_probe.py`; the
`statement:` fields of L379, L577, L579, L428 and L29; the rows for those
five, and a `stale` scan, in `collatz/standing.md`; the head of
`lean/Collatz/Core.lean`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1)
returned **refutation-failed**: "Both parts survive: R-1 is a one-line
consequence of THEOREM U (tier 1) and holds on every gap-1 hop; R-2's
bracket is proved for every near-critical hop and its conclusion follows
from L579(iv) (tier 1, not stale) applied at exactly its statement with
G = 1, M = m_N. The census clause reproduces from the committed evidence and
from an independent recount along a different map, and the gate's checks
demonstrably fail under planted defects." The grader (separately spawned
fresh-context session, Claude Fable 5.1) graded the report **PASS** and
asserted **tier 1** for L594 at `bfff36c3` -- "both parts, R-1 outright
and R-2 as the explicit conditional on L579(iv) the statement carries" --
on the record being filed as its five conditions say: this folder with the
report, the grade and the two legs as runnable files (condition 1); git
identity only and roles by model only (condition 2); the card's Standing
reconciled (condition 3); statement and proof unedited (condition 4); L379,
L577 and L579 rechecked at filing (condition 5). The grader ruled the
reviewer's incidental grep exposure immaterial and resolved the
second-cycle question by comparing routes against the first cycle's report
itself.

**Dependency rows at filing** (`collatz/standing.md` at `5155ab64`, the
grade's condition 5). L379 proved, tier 0; L577 proved, tier 1; L579
proved, tier 1; L428 open (attribution only, not an (e) citation); L29
proved, tier 0 (named only as where L579(iv) consumes divergence). No stale
mark on any of them (the table's stale rows are L302 and L303). At
`bfff36c3` L379 read tier 1; `5155ab64` lowered it to tier 0 because no
retained record warrants that tier. THEOREM U is L379's and load-bearing for
both parts, so one load-bearing premise read tier 0 in the live ledger and
the tier-1 acceptance was not in force at that filing: the card's `tier:`
stayed 0 and its Standing said so. Nothing in the record changes; the
acceptance applies once L379 again stands at tier at least 1 without a
stale mark, or a separate decision record rules otherwise. That condition
was met at the landing that filed L379's regrade and L579's re-review under
their own cards, and the card records tier 1 citing this grade, in the order
L577, L579, then L594.

**Reviewed bytes.** The statement field is byte-identical to the reviewed
text. `_proof.md` differs from the reviewed text in one gloss: its Setting
line now reads L379 as author-recorded (tier 0) where the reviewed text
read it as tier 1 (changed by `5155ab64`); no mathematical step changed.

**Legs.** Filed unchanged from the report's Appendix A and run from the
repository root (standard library only):

```sh
python3 collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/recount_c_map.py
python3 collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/math_checks.py
```

Expected output, the rerun lines, the structural disjointness of the
recount from the author's probe and the planted controls are on the
[run sheet](README.md). Both ran green from these paths at filing.

**What the record covers and does not.** A refutation-charge whole-claim
review of the mathematics on a read set that excluded the card body, the
first-cycle report, every grade and every research page. The rank-1 door
that defines "the door's refuting witness families" was outside the read
set; the reviewer identified the families with the constructions carried in
the evidence. R-2 is not checkable by counterexample search (no divergent
orbit is known); its verification is the re-derivation of the argument and
of the exact premise reading. The reviewer's Findings 2-4 are wording
repairs for a later revision and were not applied; any such edit moves the
bytes off this reviewed subject.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; the edits inside the
report, as the grade's condition 2 asks, replace the review worktree and
live checkout paths by "a read-only worktree at the commit" and "the live
checkout", drop the scratch locations from the Subject block (the two
scripts are named by their filed names; the control copies as controls
A-D; the statement extraction as a scratch file), and drop the reviewer's
machine-dependent runtime remarks from the rerun sentence. The grade's
only edit is a blank line inserted before its "Reruns" list so the list
renders (whitespace only). Reviewer and grader are identified by role and
model only.
