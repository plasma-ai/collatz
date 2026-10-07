---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2
desc: |
  Second refutation-charge review of L9, of the statement frozen on
  2026-10-07: the fresh-context reviewer's report (Claude Opus 5.5;
  refutation-failed, six editorial findings, none refuting) with its
  check.py and mutants.py, filed verbatim after the first grade; that
  grade (VOID, the report then missing); and the second grade, which
  governs (PASS, tier 1 asserted, part (b) and the V-clauses relative to
  the Barina 2020 floor).
tags: []
sources: []
created: 2026-10-07T20:32:50Z
updated: 2026-10-07T20:57:05Z
---

# theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/_index|..]]

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/check.py|check.py]]: The reviewer's self-contained independent checks, five legs: the
C/T bridge under both readings of "dips" on 3n+1 and 3n-1, the Syr
bridge, Barina 2020 Algorithm 1 as a T-descent, the V-free skeleton of
(a), (c), (d) on 3n-1 and 3n+5, and the S_V guard.

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/grade|grade]]: Grade of the second L9 refutation-charge review by a separately spawned
fresh-context session (Claude Opus 5.5): the named report.md was never
filed, so no subject, independence, restatement, checklist, weakest-step,
attack or dependency part exists to grade. The grader reran the evidence
and the reviewer's two orphaned scripts (all pass, four mutants caught)
and re-derived parts (0)-(d) with no defect found. Grade VOID; no tier
asserted.

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/grade_2|grade_2]]: Second grade of the L9 refutation-charge review of the statement frozen on
2026-10-07, by a separately spawned fresh-context grader (Claude Opus 5.5).
Checked the assignment, the filed report against every contract part, the
verbatim filing against the returned text and the first grade's conditions;
reran the evidence and the reviewer's legs and re-derived (0)-(d) and the
Barina floor. Grade PASS; tier 1 asserted.

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/mutants.py|mutants.py]]: Failing-input witnesses for check.py: four broken maps or
transcriptions, one each for the bridge, Syracuse, Barina and skeleton
legs, each of which must be caught.

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/report|report]]: 2026-10-07 tier-1 refutation-charge whole-claim review of the repaired L9
statement by a fresh-context reviewer (Opus 5.5). Attacks: the C/T/Syr
bridge under both dip readings, the Barina 2020 floor chain (descent and
join semantics, n = 1, endpoint), the S_V guard, the predecessor-tree
converse, empty-set extrema, and the V-free skeleton on 3n-1 and 3n+5.
Six editorial findings, none refuting. Verdict: refutation-failed.

***

**Subject.** L9 as frozen on 2026-10-07: the `statement:` field of
`wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index.md`, `_proof.md`
and `evidence/main.py` beside it, no premise rows, and the library source
`library/barina_2020_convergence_verification/_index.md` with its held PDF.
The 2026-10-07 correction of the statement's floor attribution makes this a
new frozen subject; the 2026-09-18 record under `../refutation_review/`
warrants no tier for it, so this is a fresh blind cycle, not a second cycle.

**Files.**

- `report.md`: the reviewer's report, verdict refutation-failed.
- `check.py`: the reviewer's independent five-leg check, filed with the report.
- `mutants.py`: the reviewer's four mutants of `check.py`, all caught.
- `grade.md`: the first grade, VOID because the report was then missing.
- `grade_2.md`: the second grade, PASS with tier 1; the judgment that governs.

**Filing facts.** The reviewer (fresh-context reviewer session, Claude Opus
5.5) wrote the report during the blind cycle, self-dated
2026-10-07T19:57:53Z, and returned it as text, because the session's harness
blocks subagent writes of report files; `check.py` and `mutants.py` were
written to this folder at 2026-10-07T19:56Z. The first grader (separately
spawned fresh-context session, Claude Opus 5.5) graded the cycle **VOID** at
2026-10-07T20:12Z because no report was filed, and asserted no tier;
`grade.md` stays filed as its own judgment of the folder as it stood then. The
commissioner filed the returned text verbatim as `report.md` on 2026-10-07 at
20:31 UTC, after the first grade, dropping only the reviewer's three-line
address note and adding a trailing newline. The second grader (separately
spawned fresh-context session, Claude Opus 5.5, distinct from the author, the
reviewer and the first grader) compared the filing with the returned text,
ruled that a report written in the blind cycle and filed afterwards meets the
contract, and graded it **PASS**, asserting **tier 1 for L9 as frozen on
2026-10-07**; `grade_2.md` is the judgment that governs L9's standing, and the
two grades do not conflict.

**Exposure ruling.** The reviewer disclosed that a directory listing showed
the names, not the contents, of `evidence/_index.md`,
`evidence/verify/_index.md` and `evidence/verify/refutation_review/`; that the
Barina library card names L9 among the floor's consumers; that it read the
helper modules `tools/core/maps.py` and `tools/core/orbits.py`, which the
evidence executes; and that the repository's standing instruction files were
in context as session setup. The second grade rules these exposures
**immaterial**: nothing in the report could only have come from them, and a
folder name says nothing about an earlier verdict or its attacks.

**Conditional clause.** Part (b), and through it the clauses of (c) and (d)
that mention V and the direction "B nonempty implies S_V nonempty", hold
relative to the statement's labeled literature input: every n <= 2^68 reaches
1 under C, from Barina 2020 (pp. 6-7) and the two bridging steps. The tier
warrants that implication; it does not certify Barina's computation, which no
repository record re-runs. Parts (0) and (a), and the rest of (c) and (d), are
unconditional.

**Dependency rows.** None consumed: the frozen statement and proof cite no
`L<n>` and `depends_on` is empty, so part (e) is met vacuously at the report
and at the grade (2026-10-07).

**Findings.** F1 to F6 are editorial or harness defects, none refuting. F1
(the proof's Remarks 2 and 3) and F5 (the labels of two `evidence/main.py`
legs) lie outside the `statement:` field, and the second grade allows them to
be corrected as it describes without disturbing this acceptance. F2, F3, F4
and F6 lie in the `statement:` field; editing them makes a new frozen subject,
which this record does not cover.

**Legs.** From the repository root, with bytecode writing disabled so that
`mutants.py`, which imports `check.py`, writes no cache into this folder:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/check.py
PYTHONDONTWRITEBYTECODE=1 python3 wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/mutants.py
```

At the second grade (2026-10-07) `check.py` printed ALL LEGS PASS, exit 0, and
`mutants.py` caught four of four mutants, exit 0; `evidence/main.py` printed
ALL CHECKS PASS (10 checks) in full and quick modes, exit 0.

On filing, three list items of `report.md` were set off by blank lines for the
wiki's list check; no word of the report changed otherwise.
