---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2
desc: |
  Fresh blind refutation-charge whole-claim review of L289 as frozen
  on 2026-10-07: the report by a fresh-context reviewer (Claude Opus
  5.5; verdict refuted-as-stated -- "no finite set of Mahler
  coefficients constrains" the level and "no finite window is
  U-stable" are false, the displayed core survives) and the grade by a
  separate fresh-context grader (Claude Opus 5.5; PASS, no tier
  asserted), with the reviewer's legs and the grader's checks.
tags: []
sources: []
created: 2026-10-07T23:25:17Z
updated: 2026-10-07T23:42:19Z
---

# theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/_index|..]]

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grade|grade]]: Grade of the 2026-10-07 L289 refutation-charge whole-claim review by a
separate fresh-context grader (Claude Opus 5.5): filed report confirmed
identical to the returned text, contract and independence checks with a
materiality ruling, reruns of the author evidence and the reviewer's legs,
and the grader's own re-derivations and checks of the refuting witness.
Grade: PASS on the verdict refuted-as-stated; no tier asserted.

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grader_checks.log|grader_checks.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grader_checks.py|grader_checks.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/report|report]]: 2026-10-07 tier-1 refutation-charge whole-claim review of L289 by a
fresh-context reviewer (Claude Opus 5.5). Attacks: closed forms proved for
all k by generating functions, the valuation induction, sharpness, the
operator band and identity, and every consequence sentence. The core
mathematics survives, but the sentence "no finite set of Mahler coefficients
constrains" the level is false. Verdict: refuted-as-stated.

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/review_legs.py|review_legs.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/review_legs_output.txt|review_legs_output.txt]]: ...

***

Files in this folder, one line each:

- `report.md`: the reviewer's report, verdict **refuted-as-stated**.
- `grade.md`: the grade, **PASS** on that verdict, no tier asserted.
- `review_legs.py`: the reviewer's five exact-arithmetic legs (A-E).
- `review_legs_output.txt`: the reviewer's run of `review_legs.py`.
- `grader_checks.py`: the grader's checks G1-G3 by separate routes.
- `grader_checks.log`: the grader's run of `grader_checks.py`.

**Subject.** L289 as frozen on 2026-10-07, read through the
commissioner's extraction built at 22:58Z that day: the `statement:`
field with its Conventions and Scope paragraphs of
`wiki/theory/wall/foundations/L289_exact_mahler_data/_index.md`,
`wiki/theory/wall/foundations/L289_exact_mahler_data/_proof.md`, the
evidence program
`wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`,
and the statement field and `wiki/standing.md` row of the one premise,
L30. No library sources. The card was last written at 22:58:54Z, after
the extraction; the grader diffed the statement field, the Conventions
and Scope paragraphs and the proof page against the extraction at
grading time and found them identical (the proof page apart from its
front matter). The report gives the freeze date but no UTC time; the
grade rules this a record blemish, cured by the time it supplies.

**Reviewer and grader.** The reviewer is a fresh-context session of
Claude Opus 5.5, given only the assignment, not the author and with no
prior context on L289. The grader is a separately spawned
fresh-context session of Claude Opus 5.5, distinct from the author and
the reviewer.

**Filing facts.** The reviewer wrote the report during the blind
cycle; its tooling did not allow it to write report files, so it
returned the report's full text as its assignment asked. The
commissioner filed that text verbatim as `report.md` on 2026-10-07 at
23:24Z, before the grade. The grader compared the filed file with the
returned text kept outside the repository and found them identical
byte for byte, and ruled that a report written during the blind cycle
and filed verbatim by the commissioner meets the contract. The
reviewer wrote `review_legs.py` and `review_legs_output.txt` into this
folder itself at 23:06Z. The grader wrote `grader_checks.py` and its
output `grader_checks.log` here, and the grade at 23:29Z.

**Verdict and grade.** The report's strongest attack refuted the (3)
sentence "no finite set of Mahler coefficients constrains it": the
head c_k = (-1)^k for k < 2^m, carried by 1_{2^m Z_2}, forces the
level to be at least m, for every m. It also found the (4b) sentence
"no finite window is U-stable" false at the window {c_0}
(U_{0,m} = [m = 0]), and true but unproved for W >= 1; the
tail-invariance inference of (3) true but
unproved (F2); attainment called load-bearing in the Scope but proved
only for m = 1 (F4); and two wording findings (F5, F6). The displayed
core survived every attack. The grader re-derived the refuting
witness by hand, ruled the literal reading of "constrains" operative,
reran the author evidence (24 checks, exit 0) and the reviewer's legs
(output identical to the filed run), checked G1-G3 by separate routes,
and graded **PASS** on **refuted-as-stated**, with no tier asserted.
Section (6) of the grade records that the 2026-09-18 grader read the
same sentences charitably; both judgments are preserved, and this
grade governs the subject frozen on 2026-10-07.

**Exposure and ruling.** The report discloses two exposures: a
directory listing of `evidence/verify/` showed the names of two
entries there (an `_index.md` and a folder `refutation_review`),
whose contents were not opened; and a one-line search of
`wiki/standing.md` printed the first 20 characters of the L289 row
(its id and part of its name, not its status or tier). The grader
ruled both immaterial by the content test: nothing in the report could
only have come from them.

**Reruns.** From the repository root:

```sh
W=wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2
python3 $W/review_legs.py
python3 $W/grader_checks.py
PYTHONPATH=. python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py
```

`review_legs.py` ends `ALL LEGS PASS` and `grader_checks.py` ends
`ALL GRADER CHECKS PASS`, each exit 0; the author evidence prints 24
`[ok]` checks, exit 0.

**Standing.** This record warrants no tier. The card records tier 0
citing `grade.md` and `report.md`, carries the corrected statement of
2026-10-07 (a new frozen subject holding no tier) as the grade's fourth
condition names, and lists F5 and F6 as open wording findings.
