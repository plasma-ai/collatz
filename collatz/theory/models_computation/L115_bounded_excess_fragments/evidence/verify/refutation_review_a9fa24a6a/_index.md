---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a
desc: |
  Independent refutation-charge whole-claim review of L115 at subject
  revision a9fa24a6a: the reviewer's report (verdict refuted-as-stated on
  clause (ii)'s upper implication, with an exact witness) and the separate
  grader's grade (PASS, no tier), both by fresh-context sessions identified
  by role and model, with the reviewer's independent leg, the grader's
  spot-check and both recorded outputs; the record the clause (ii) repair
  answers.
tags: []
sources: []
created: 2026-09-18T02:00:00Z
updated: 2026-09-18T02:33:56Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/grade|grade]]: Grade of the L115 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, the grader's own exact re-derivation of the clause (ii) witness
and of the anti-coverage inputs, reruns of the author evidence and of the
reviewer's leg; grade PASS, no tier asserted, with conditions for
integration (the clause (ii) repair, the clause (v) horizon, L498's
standing for part (iii), consumer reassessment).

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/grader_leg_rerun.out|grader_leg_rerun.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/independent_leg.out|independent_leg.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/independent_leg.py|independent_leg.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/report|report]]: Refutation-charge whole-claim review of L115 at revision a9fa24a6a by a
fresh-context session (Claude Fable 5.1): fourteen attacks on the fragment
ledger, the block family, the sixteen certificate cells, the anti-coverage
chain, the witnesses and the b-blind recounts, with a runnable independent
leg and five planted controls; verdict refuted-as-stated on clause (ii)'s
upper implication at num/den = 3, E = 2, k = 1, every other clause and
every certified cell surviving.

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/spotcheck.py|spotcheck.py]]: ...

***

**Subject.** L115 at revision `a9fa24a6a`
(`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), read from a read-only worktree
of that revision. Paths read: the whole of
`collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`
(the `statement:` field, parts (i) to (v), with the card's convention block,
is the subject; the card's other sections were displayed and are disclosed in
the report), `_proof.md`, `evidence/_index.md`, `evidence/main.py` and
`evidence/util/fragments.py`; the `statement:`, `id:`, `status:` and `tier:`
fields of L497, L498 and L47; `wiki/verification.md` and the Tiers section of
`wiki/anatomy.md`; the header and the L47, L115, L497 and L498 rows of
`collatz/standing.md`, with a scan for `stale` marks (L302 and L303 only).

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refuted-as-stated** on Finding 1 alone: clause (ii)
quantifies its upper rate implication over every rational num/den > 1, and
the instance num/den = 3, E = 2, k = 1 (m = 3, L = 512) satisfies the
hypothesis maxcol_E den^L < num^L and violates the conclusion
S_E(k) <= (2 den/num)^L (num/den)^k, since S_2(1) = 1 > 3 (2/3)^512 (the
conclusion fails for k = 1, ..., 380). The proof's chaining step silently
needs 2 den/num >= 1. Every other clause survived: (i) in full; (ii) for
1 < num/den <= 2, including all sixteen certified cells, whose conclusions
were checked directly against exact S_E(k) to k = 3000; (iii) as an argument
from its two inputs, with the crossing J1 = 18409 and the E0 = 12
incompatibility confirmed; (iv) and (v) in full. Findings 2 to 5 carry no
verdict weight: L498 at tier 0 is load-bearing for (iii); clause (v)'s stated
re-verification horizon (k <= 16 for three rigs) exceeded what the committed
evidence runs (k <= 14 for m = 3, k <= 12 for m = 5); "largest passing
lower, smallest passing upper" is relative to the evidence's 17-entry ladder;
the proof's m = 5 aside "keeps positive mass in the limit" is unproved. The
grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) graded the report **PASS** and asserted **no tier**: a PASS on a
review whose verdict is refuted-as-stated confers none. The grader's own
exact re-derivation confirmed the witness (every level matrix has column sums
at most 2, so the upper hypothesis holds for num/den = 3 at every E while the
conclusion fails at k = 1), the sixteen cells' (ii) conclusions to k = 1500,
the crossing J1 = 18409 and the L498 constant, and reran the author evidence
(quick 20/20, full 37/37) and the reviewer's leg green.

**Dependency rows.** The report read `collatz/standing.md` at `a9fa24a6a`:
L497 proved, tier 1; L498 proved, tier 0; L47 proved, tier 0; no stale mark
on any of the four rows. L498(b) supplies the decay input of part (iii) and
is the tier-0 load-bearing citation of Finding 2; L47 was read as
definitional material, its Terras bijection re-derived in the report. At this
filing the live ledger reads L497 at tier 0 as well (lowered at `d27d5376c`
for want of a retained record of its own), so both rate inputs of part (iii)
and the block superset of part (ii) are consumed at tier 0.

**Repair and standing.** The card's clause (ii) is repaired at this filing to
quantify the upper implication over 1 < num/den <= 2, the range every
certified cell satisfies (the vacuous m = 5, E = 32 cell sits at exactly 2),
and `_proof.md`'s chaining step states the hypothesis 2 den/num >= 1 it
needs; clause (v)'s horizons now read k <= 14 for (3,+1), (3,-1) and k <= 12
for (5,+1), (5,-1), what `evidence/main.py` runs (the grade's second
condition). The proof's m = 5 aside named by Finding 5 is unchanged. The
repaired statement is a new frozen statement that this record does not by
itself warrant at tier 1: the card stays `status: proved` for the repaired
statement, author-recorded (tier 0), with a fresh review of it owed, and its
Standing opens with this record. Independently of the repair, the grade's
third condition stands: tier 1 for the whole claim needs L498 at tier at
least 1 without a stale mark, or part (iii) restated as explicitly
conditional on L498(b).

**Consumers.** The grade's fifth condition, applied at this filing: L495
(`depends_on: [L115, L494]`; tier 0 in the live ledger, tier 1 when the grade
read it at `a9fa24a6a`) carries L115's certified bracket rows for E in
{2, 4, 5, 6, 7, 8, 16} as statement data, all with upper rate at most 2,
inside the surviving range, so its reading of L115 did not rely on the
refuted quantifier range; its card records that reading, and no stale mark
applies, since L495 has no verified standing for the narrowing to
invalidate. L647 consumes L115(i) only, which survived. No page outside the
L115 folder cites L115(ii): the citing sites name L115(i) or L115 without a
clause.

**Legs.** `independent_leg.py` is the reviewer's independent implementation
(exact integer and `Fraction` arithmetic: ledger, nesting and gate to
k = 400 for E < 60; the block family by factor scan; column sums by forward
propagation; the (ii) conclusions to k = 3000 for every certified cell; the
boundary probe at num/den = 3; the crossing and the share algebra; witnesses
to j = 70000; raw-orbit recounts at the pre-repair statement's horizons); it
imports the author evidence's `interval_blocks` only to compare block sets,
as the report discloses. `independent_leg.out` is the reviewer's recorded
output and `grader_leg_rerun.out` the grader's rerun of it. `spotcheck.py` is
the grader's exact re-derivation of the two load-bearing steps (Finding 1 and
the inputs of Finding 2) with the clause (v) horizon check, which reads the
text of `evidence/main.py`. Each leg resolves the repository root from its
own location, so it runs from anywhere; from the repository root:

```sh
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/independent_leg.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/spotcheck.py
```

`independent_leg.py` prints one `[ok]` line per check (48 of them) and ends
`FAILS: none`, exit 0, in about 11 s; `spotcheck.py` prints its step results
and ends `ALL OK: True`, exit 0. At this filing both ran from this folder
with Python 3.12 and exited 0, the leg's output identical to
`independent_leg.out` modulo timings and its trailing `LEG EXIT=0` line,
which the leg does not print; they read the worktree's
`evidence/main.py` and `evidence/util/fragments.py`, which are byte-identical
to their `a9fa24a6a` versions (`git diff a9fa24a6a -- <paths>` empty), and
neither leg reads the repaired card. The refutation itself needs no
computation. The five planted controls the report describes were one-edit
scratch copies of the frozen `evidence/` and are not filed.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`a9fa24a6a`, under the full report contract: restatement, checklist, three
re-derived weakest steps, the strongest attack, the dependency reading; the
computational attacks are finite searches supporting re-derived proofs. It
does not review the repaired statement, L497, L498 or L47, and it asserts no
tier. The reviewer disclosed that printing the card displayed its Standing
and Roadmap prose; the grader weighed the exposure and found no independence
breach.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; inside the texts the scratch
locations of the report and the leg are replaced by this folder's paths, the
review worktree is named neutrally instead of by a path outside the
repository (the grade's Subject line re-wrapped where that replacement left
it unreadable), and the grade's `work/` and `grader_work/` are the reviewer's
and the grader's scratch sub-folders at review time, whose filed files sit
flat in this folder. The report's sentences that place the leg in session
scratch beside it and say no durable record was filed under
`evidence/verify/` describe the review time, when the subject was read-only,
and now carry this folder's path for the leg; the leg and this record are
filed here. In the two legs, one machine-local absolute path each
(the `sys.path` insertion in `independent_leg.py`, the `open` of
`evidence/main.py` in `spotcheck.py`) is resolved from the file's own
location with `pathlib` instead, and `Path` is imported; no check changed.
Reviewer and grader are identified by role and model only.
