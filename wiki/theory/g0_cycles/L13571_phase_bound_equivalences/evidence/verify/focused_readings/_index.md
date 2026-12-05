---
name: theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings
desc: |
  Two focused reports of 2026-12-05, each filed whole with its program,
  on results of the closing text of working notes of October 2026 on
  L526. The first reader read six results line by line: it repaired
  three statements, found two to stand and found one clause false,
  which it replaced. The second reader read the four repairs and found
  each to stand, and the first reader's reason for each to be right.
  The record of L13571, L13572, L13573 and L13574. No tier.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/_index|..]]

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/audit.py|audit.py]]: ...

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/first_reader_report.txt|first_reader_report.txt]]: ...

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/refcheck.py|refcheck.py]]: ...

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/second_reader_report.txt|second_reader_report.txt]]: ...

***

**Files.**

- `first_reader_report.txt`: the first reader's report, whole, 742
  lines. Its first line gives one word for each of six results of the
  closing text: `REPAIRED STANDS REPAIRED BROKEN STANDS REPAIRED`. It
  prints its program at lines 195 to 739.
- `audit.py`: the first reader's program, copied from that block.
- `second_reader_report.txt`: the second reader's report, whole, 612
  lines. Its first line gives one word for each of five statements
  that the first reader wrote for filing:
  `STANDS STANDS STANDS STANDS STANDS`. It prints its program at
  lines 182 to 609.
- `refcheck.py`: the second reader's program, copied from that block.

Each report names its writer by role and model in its third line.
Both are focused reports under `docs/verification.md` "When to
verify", and neither carries a tier.

**Subject.** Both readings were made on 2026-12-05 (UTC).

- The first reader read six results of the closing text of working
  notes of October 2026 on L526, with the definitions and the
  foundations they rest on, and the statement of the problem that
  those notes were given. Both texts are kept as a snapshot in the
  claim's folder `evidence/assets/focused_readings/`: the closing
  text as `judge_proofs.txt`, cut after its line 688, and the
  statement of the problem as `statement.txt`. What followed line 688
  in the notes, their rulings on the proposals, an assessment of
  barriers and plans, was not given to the readers and is not kept. The report cites the first by bare line numbers
  and the second by numbers marked S. It also read pages of this
  repository as they stood that day, which it names in its paragraph
  "Materials and limits".
- The second reader read the first reader's statements for filing and
  its arguments for four of the six results, against the same two
  texts, which it calls P and PS. It cites the first report as R1,
  by line.

**The names the reports use, and where each thing is.**

| In the reports | What it is | Where it is |
| --- | --- | --- |
| `inputs/sources/phase_bound/judge_proofs.txt`; P | the closing text | `evidence/assets/focused_readings/judge_proofs.txt` |
| `statement.txt`; S; PS | the statement of the problem | `evidence/assets/focused_readings/statement.txt` |
| R1 | the first report | `first_reader_report.txt`, with the same line numbers |
| `certs.py`, `shadow_check.py` | two scripts of the notes | `evidence/assets/focused_readings/`, with six more |
| `inputs/task.md` | each reader's assignment | not held |
| `RUNS.txt`; the files ending in `.out`; `conv_check.py`, `f_coverage.py`, `tp_check.py`, `twin_fence_F.py` | the run log, outputs and other scripts of the notes | not held |
| R2, G, GS | the first reader's report on another closing text, that text, and its statement of the problem | not held here: they belong to the fifth item of the second report |

**What the record establishes.** No tier, and no grade was asked. For
each result, in the order of the first report:

| Result of the closing text | Its lines | First report | Second report | Filed as |
| --- | --- | --- | --- | --- |
| J3, the phase bound and the estimate (8) | P 87-105 | repaired (finding 1) | stands; the reason is right, with one distinction (section 1) | L13571, part 1 |
| J4, the slice | P 107-119 | stands (finding 2) | not asked | L13571, part 2 |
| J13, the cofactor fence | P 293-310 | repaired (finding 3) | stands; the reason is right (section 2) | L13572 |
| J8, the pinning law | P 174-200 | one clause false; replaced (finding 4) | stands; the reason is right (section 3) | L13573 |
| J31, two-run words of adjacent Christoffel words | P 610-627 | stands (finding 5) | not asked | no claim: one sentence on the research page that holds the proof of L411 |
| J22, the mirror of the bulk estimate | P 446-480 | repaired (finding 6) | stands; the reason is right (section 4) | L13574 |

The foundations, the closing text's Part 0 (P 13-68), are audited at
lines 29 to 33 of the first report and again in section 1 of the
second. What each reader repaired and confirmed is on the card of
each claim, under Standing.

**The fifth item of the second report.** Its section 5 is on a result
of another closing text, a count of classes for a criterion on words
of exponents, which another claim files. It cites that material as
R2, G and GS. The report is kept whole, and nothing on the four cards
here rests on section 5. The six lines that begin `classes` in what
`refcheck.py` prints belong to it.

**What the readings did not cover.** In their own words, in the
paragraph "Materials and limits" of the first report and "Scope and
limits" of the second: neither reader reran the programs of the
notes; the first did not read the other results of the closing text
as theorems, inspect the two publications in print or establish
priority; the second did not read the results that the first passed
without a repair; neither summed the whole kernel on the large cells
of J22, where a lower bound is certified by counting words; and
neither establishes L526 or a bound for the phase sum on cells of
positive conductor.

**Filing edits.** The two reports have no page header: line n of each
file is line n of the report as returned, so that the line numbers
the second report and the cards cite are exact. The programs are
copied from the fenced blocks without change. In the first report
two lines are edited, each inside its line:

- line 124: the sentence that says which texts of the two
  publications were read now says "I read **transcriptions**; no
  file of Halbeisen–Hungerbühler (1997) is held.";
- line 185: the path of a transcription of that paper is replaced by
  "a transcription of Halbeisen–Hungerbühler (1997), of which no file
  is held".

The second report is unchanged. In the snapshot, 25 places are edited
inside their lines, and no line is added, removed or moved:

| File | Lines | What stood there | What stands there |
| --- | --- | --- | --- |
| `judge_proofs.txt` | 2 | the path of the folder of the notes that held the text | "the folder of the working notes that holds this text" |
| `judge_proofs.txt` | 104 (twice), 160, 230, 322, 395, 491, 521 | the folder name of one of five proposals of the notes | "the arithmetic proposal", "the refute proposal", "the consumer proposal", "the fourier proposal" and "the cramer proposal" |
| `judge_proofs.txt` | 669 | the path of a wrapper script | "a wrapper script of the notes" |
| `statement.txt` | 3, 174 | the path of a folder of the notes | "a folder of the working notes (not held)" |
| `statement.txt` | 62 | the name of a worktree | "another worktree" |
| `statement.txt` | 134 | the name of a session, before a file name | "another session's" |
| `statement.txt` | 137 | the folder name of a survey, before the word digest | "the survey digest" |
| `statement.txt` | 163 | the path of a working note under a tool's folder | its file name, and "a working note of the root session (not held)" |
| `statement.txt` | 164, 165, 168, 169, 171, 172 | a prefix that stood for the checkout, before a path of this repository | nothing: the path now starts at the repository root |
| `statement.txt` | 165 | the name of a session, before the word drafts | "Drafts in another worktree" |
| `statement.txt` | 166 | the name of a role and the path of a working note under a tool's folder | "Frontier note of another session: frontier.md, a working note (not held)." |
| `statement.txt` | 167 | the path of a file of the notes | "digest.md, a file of the working notes (not held)" |

The eight scripts of the notes kept beside the snapshot are unchanged.
Both texts keep the words of the notes for their roles and their
proposals.

**Rerun.** From the repository root, each reader's program runs alone
and takes no argument and no input file:

    python3 -I -B -S wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/audit.py
    python3 -I -B -S wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/refcheck.py

Each needs the standard library only and exits 0 when every assertion
holds; under `-O` the assertions are not run. Each takes well under a
minute. The claim's entry point `evidence/main.py` runs both in this
way and compares what they print, line by line, with the 32 and the
12 lines that the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/_index|evidence page]]
gives.
