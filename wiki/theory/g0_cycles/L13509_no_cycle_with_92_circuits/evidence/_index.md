---
name: theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence
desc: |
  Exact checks for the exclusion of cycles with 92 circuits: the
  exhaustive test that proves the lemma on two runs at its five
  cutoffs, the same test against direct iteration at a small cutoff,
  the chain of cutoffs and the ceiling on the odd elements, and the two
  printed bounds at m = 92.
tags: []
sources: []
created: 2026-11-30T18:57:34Z
updated: 2026-11-30T19:01:03Z
---

# theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|..]]

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence/main.py

The run takes about a second; `--quick` runs the same checks. Exit
status 0 means every check passed. All arithmetic is exact, in integers
and rationals.

**What the checks can and cannot show.** Check 1 is the proof of clause
(a): the lemma is a finite statement, and the program tests every case.
Checks 3 and 4 confirm the numbers of clauses (b) and (c). The run does
not check the two published statements that clause (c) takes as
printed.

**What is checked.** Section numbers are those of the
[proof page](../_proof.md).

1. **Section 2, the lemma on two runs.** For each `(h, b)` of
   `(100, 124)`, `(173, 197)`, `(289, 313)`, `(473, 497)`, `(764, 788)`,
   every depth `1 <= d <= h` and every gap `1 <= g <= h + d`: the least
   positive odd u with `2^(g + b + 1 - d)` dividing `3^d u + 2^g - 1`
   exceeds `2^(h - d)`. The pairs `(d, g)` tested number 15050, 44980,
   125426, 335830 and 875926, with no exception.
2. **The test against direct iteration.** Over every odd z with
   `z + 1 <= 2^14`, the largest number of odd terms in two consecutive
   runs is found by iterating T. The test of check 1 passes at that
   number and finds a true violation one below it.
3. **Section 3, the chain.** `3^200 < 2^317`; each cutoff is the one
   before plus `ceil(117 b / 200)`, giving 173, 289, 473, 764 and 1225;
   the first ten circuits have at most 1919 odd elements; and
   `1919 + 1225 sum_(j <= 81) (317/200)^j` lies below
   `52890793184393570555` and within 1 of it.
4. **Section 4, the two printed bounds at m = 92.**
   `5.1825 * 10^7 * 92^2 * (317/200)^92 + 1 < 2^100`, and the ceiling of
   check 3 is below `5.29 * 10^19`, which is below `7.76 * 10^19`.
