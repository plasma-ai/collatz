---
name: theory/g0_cycles/L13572_cofactor_fence/evidence
desc: |
  Where the checks of L13572 are: the programs are filed with L13571
  and run by its entry point. The parts that test the cofactor fence
  are the first reader's functions fences and half_counts, the second
  reader's function fence_pin, and the scripts fence_check.py,
  misc_exact.py and certs.py of the working notes.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13572_cofactor_fence/evidence

[[theory/g0_cycles/L13572_cofactor_fence/_index|..]]

***

This claim has no program of its own. Its checks are parts of the
programs filed with
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/_index|the evidence of L13571]],
which gives the commands, the run times and what each run prints.
From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The run takes about two minutes; `fence_check.py` takes about one of
them and is left out with `--quick`. The parts that test this claim,
all in exact integers and fractions:

- **The first reader's program**, `audit.py`, function `fences`. For
  the maps with $3y+5$ and $3y+1$ at the ratio $3/5$, and with
  $3y-1$ at the ratios $2/3$ and $7/11$, it computes the largest
  least element that the product of the ratios allows (28, 5, 5 and
  35) and lists every cycle below it; these are the four lines
  `minima` of its output, each cycle given as least element, period
  and number of odd elements. From the lists it gets the counts 10,
  0, 3 and 11 at $r=1,2,5,11,12,101,1001$, checks that each carry is
  the cycle point times $|\Delta_r|/e$, checks the lower bound of
  clause (b) on the deep cells, and recomputes five more cofactor
  counts and the exact values behind five ratios. The function
  `half_counts` counts residues of half words on the 24 even strip
  cells up to length 40 and finds $c(\Delta/5)=10$ at the cell
  $(40,24)$ (the line `two-half cofactor 10 3`, where 3 is the count
  inside the slice of L13571). The function `basic` holds the
  integer comparisons for $1-h(3/5)>1/35$ and $1-h(5/8)>1/22$ and
  the orthogonality identity of clause (a) at the divisors of small
  conductors.
- **The second reader's program**, `refcheck.py`, function
  `fence_pin`. It builds, for each of the three maps, the map from an
  odd start up to the cap to the next odd value up to the cap, and
  reads the cycles off it (the three lines `cycles`); recomputes the
  caps; counts at thirteen cells, among them $(50010,30006)$ at the
  cofactor 5 and $(30033,20022)$ and $(110077,70049)$ for the map
  with $3y-1$; and checks the upper bound of the readers' remark at
  $r=6,8,10,10002$. Its function `phase` checks clause (a) on four
  base cells at $r=1,2,3$.
- **Scripts of the working notes.** `fence_check.py` counts by
  residues of half words: $c(\Delta/5)=10$ and $H=0$ on the cells
  $(5r,3r)$ for $r=1,\dots,10$, and the counts 54, 80, 31, 38 and 43
  at five other cells. `misc_exact.py` prints the lower bounds of
  clause (b) at $(486,306)$ and $(62,36)$. `certs.py` prints the
  displays of $1-h(3/5)$ and $1-h(5/8)$.

**What is not checked.** Clause (c) is a statement about all large
even $r$; the runs check its steps and the cells named. The count
for every $r$ rests on Lemma 4.2 of the proof page, which both
programs check and which can be checked by hand.
