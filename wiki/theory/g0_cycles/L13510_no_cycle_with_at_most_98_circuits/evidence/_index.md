---
name: theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence
desc: |
  Exact checks for the exclusion of cycles with 92 to 98 circuits: the
  exhaustive test that proves the lemma on two runs at eleven cutoffs
  up to 2^12832, the same test against direct iteration at a small
  cutoff, the chain of cutoffs and the ceiling for each circuit count,
  the printed bounds, and a control with one use of the lemma fewer.
tags: []
sources: []
created: 2026-11-30T19:34:02Z
updated: 2026-11-30T19:38:10Z
---

# theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence

[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|..]]

[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence/main.py

The full run takes about a quarter of an hour, nearly all of it at the
two largest cutoffs. `--quick` takes a few seconds. Exit status 0 means
every check passed. All arithmetic is exact, in integers and rationals.

**What the checks can and cannot show.** Check 1 is the proof of clause
(a): the lemma is a finite statement, and the program tests every case.
The full run tests all eleven cutoffs. `--quick` tests the first seven,
104 to 2012, which is the part of the lemma that 92, 93 and 94 circuits
need; for 95 to 98 circuits only the full run is a proof. Checks 3 and
4 confirm the numbers of clauses (b) to (d). The run does not check the
published statements that clauses (c) and (d) take as printed.

**What is checked.** Section numbers are those of the
[proof page](../_proof.md).

1. **Section 2, the lemma on two runs.** For each cutoff h among 104,
   179, 298, 487, 786, 1260, 2012, 3204, 5093, 8087 and 12832, with
   `b = h + 24`, every depth `1 <= d <= h` and every gap
   `1 <= g <= h + d`: the least positive odd u with
   `2^(g + b + 1 - d)` dividing `3^d u + 2^g - 1` exceeds `2^(h - d)`.
   The pairs `(d, g)` tested number `h^2 + h (h + 1)/2`, from 16276 at
   the first cutoff to 246996752 at the last, with no exception.
2. **The test against direct iteration.** Over every odd z with
   `z + 1 <= 2^14`, the largest number of odd terms in two consecutive
   runs is found by iterating T. The test of check 1 passes at that
   number and finds a true violation one below it.
3. **Section 3, the chain and the ceilings.** `3^200 < 2^317`; the
   chain starts at 104 and each cutoff is the one before plus
   `ceil(117 b / 200)`; and for each m from 92 to 98 the bound on the
   number of odd elements lies below the integer in the proof's table
   and within 1 of it, and that integer is below `5.55 * 10^19`.
4. **Section 4, the printed bounds.** For each m from 92 to 98,
   `5.1825 * 10^7 m^2 (317/200)^m + 1 < 2^104`; and `5.55 * 10^19` is
   below `7.76 * 10^19`.
5. **A control.** With one use of the lemma fewer, the bound is above
   `7.76 * 10^19` for every m from 92 to 98. So no cutoff of the chain
   can be dropped.
