---
name: theory/g0_cycles/L13573_closing_count_pinning_law/evidence
desc: |
  Where the checks of L13573 are: the programs are filed with L13571
  and run by its entry point. The parts that test the pinning law are
  the first reader's function pins, the second reader's function
  fence_pin, and the scripts pin_census.py, misc_exact.py and
  certs.py of the working notes.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13573_closing_count_pinning_law/evidence

[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|..]]

***

This claim has no program of its own. Its checks are parts of the
programs filed with
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/_index|the evidence of L13571]],
which gives the commands, the run times and what each run prints.
From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The run takes about two minutes. The parts that test this claim, all
in exact integers and fractions:

- **The first reader's program**, `audit.py`, function `pins`. On
  every cell with $1\le K\le A\le512$ and on thirteen larger cells,
  131341 in all, it computes $M$ from the two defining inequalities,
  lists every cycle of $T$ and of $T'$ with least element up to the
  largest $M$ (330749 for $T$, 5077796 for $T'$; the cycles found
  have the least elements 1 for $T$ and 1, 5, 17 for $T'$), and
  checks on each cell: clause (a) for the cycles met; $H\le AM$; the
  second sentence of clause (b) with the cutoff 10000001; clause
  (c); clause (d); clause (e) in integers; and the bound
  $H\le2AK/3$ of clause (f) on cells with $2D\ge2^A$. Its output
  line `pin` ends with the list of the cells where that last bound
  fails, `[(1, 1)]`, and with the cells of the largest ratio of
  clause (c) for $A\le300$. Two more lines give $M$ at the cells
  $(24727,15601)$ and $(50508,31867)$, where clause (c) is checked.
  The function `basic` holds the two integer comparisons of clause
  (e).
- **The second reader's program**, `refcheck.py`, function
  `fence_pin`. On every cell with $1\le K\le A\le600$: $M$ by its
  defining inequalities, $M=0$ exactly when $A>2K$, clause (c),
  equality in it exactly at $(1,1)$, and on cells with $2D\ge2^A$
  the bounds $3M\le2K$ or $M\le K$ and
  $3\lceil M/2\rceil\le2K$ that the proof of clause (f) uses. It
  also counts $H$ at the cells $(1,1)$, $(12,8)$, $(6001,6001)$,
  $(60006,30003)$ and $(50010,30006)$, with the values 1, 3, 1, 2
  and 0.
- **Scripts of the working notes.** `pin_census.py 300 400 20000`
  checks clause (c) on the 45150 cells with $A\le300$;
  `misc_exact.py` prints the largest ratios of clause (c);
  `certs.py` asserts the comparisons K3 and K4 of clause (e).

**What is not checked.** The clauses are proved for every cell, and
the runs reach the cells named. The hypothesis of the second sentence
of clause (b) is checked inside the first reader's program up to its
own cutoff only, and the claim does not rest on that.
