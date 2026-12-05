---
name: theory/g0_cycles/L13571_phase_bound_equivalences/evidence
desc: |
  The evidence of L13571, L13572, L13573 and L13574: an entry point
  that reruns the two readers' programs and six scripts of the working
  notes, each as it was written, and compares what they print; the
  record of the two readings; and a snapshot of the closing text and
  of the statement of the problem. Exact arithmetic. It tests the
  steps of the proofs and the finite statements; no equivalence with
  L526 can be tested.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13571_phase_bound_equivalences/evidence

[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|..]]

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/_index|verify/]]: The readings of L13571, L13572, L13573 and L13574: one record,
focused_readings/, with the two focused reports of 2026-12-05 and
the two readers' programs. No tier.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The full run takes about two minutes, and about half a minute with
`--quick`, which leaves out the two slowest scripts. Exit status 0
means that every program below exited with status 0 and printed the
expected lines. A full run prints 17 lines marked `[ok]` and then
`ALL CHECKS PASS (17 checks)`; a run with `--quick` has 12.

**What it holds.** No program here was written by the author of the
cards. The folder holds:

- `main.py`, the entry point;
- `verify/focused_readings/`, the record of the two readings, with
  the readers' programs `audit.py` and `refcheck.py`;
- `assets/focused_readings/`: the snapshot of the closing text
  (`judge_proofs.txt`) and of the statement of the problem
  (`statement.txt`), and eight scripts of the working notes, as they
  were written: `jlib.py` and `mitm_census.py`, which the others
  import, and `certs.py`, `misc_exact.py`, `shadow_check.py`,
  `pin_census.py`, `brute_census.py` and `fence_check.py`. These six
  are the scripts that the four proofs of the closing text cite. Each
  ran as it stands, and each printed what the notes recorded for it.
  `fence_check.py`, `brute_census.py` and `mitm_census.py` need
  numpy.

The readers' programs and the notes' scripts check with bare
assertions. The entry point starts each in a process of its own with
an explicit command line and in isolated mode, so the assertions run
whatever its own options are.

**Arithmetic.** Integers and fractions, and rational enclosures of
logarithms in the readers' programs. `fence_check.py` and
`brute_census.py` hold carries in 64-bit integers, below $2^{62}$ by
a guard of their own. The decimals that the scripts print are
displays, and none decides a check.

## The first reader's program

    python3 -I -B -S wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/audit.py

About a quarter of a minute. It prints 32 lines:

    slice 166860 13387581 18567/29428
    two-half cofactor 10 3
    two-half strip cells 24
    minima 5 3 5 28 [(1, 3, 1), (5, 2, 1), (19, 5, 3), (23, 5, 3)]
    cofactor slice 10 3
    minima 5 3 1 5 [(1, 2, 1)]
    minima 3 2 -1 5 [(1, 1, 1), (5, 3, 2)]
    minima 11 7 -1 35 [(1, 1, 1), (5, 3, 2), (17, 11, 7)]
    cofactor ratio floor in millionths 486 306 2160276514532540
    cofactor ratio floor in millionths 62 36 38784693
    cofactor ratio floor in millionths 30 18 15869944
    cofactor ratio floor in millionths 40 24 26000151
    cofactor ratio floor in millionths 50 30 39041975
    pin 131341 {1: 330749, -1: 5077796} [(1, 1)] [(-1, (1, 1)), (1, (233, 147)), ('interior', (84, 53))]
    large pin 24727 15601 285817586
    large pin 50508 31867 1462137654
    two runs 10 [('0', '1')]
    two runs 110 [('0', '1'), ('01', '1')]
    two runs 11110111000 []
    blocks 3175 3165 648984 [('0', '01'), ('011', '1')]
    interval in units 1e-10 6309297535 6309297536
    interval in units 1e-10 6309287964 6309287965
    interval in units 1e-10 500422912 500422913
    interval in units 1e-10 5807795407 5807795408
    interval in units 1e-10 1271307450 1271307451
    interval in units 1e-10 623237742 623237743
    interval in units 1e-10 147718639 147718640
    interval in units 1e-10 290494055 290494056
    interval in units 1e-10 455659970 455659971
    inside reflected window 1 74 1584963500794 1000001000074 1000000
    inside reflected window 5 274 6339853003705 4000002000548 2000000
    inside reflected window 17 546 77663173541341 49000007003822 7000000

Its parts, by the function that holds them:

- `basic`: the foundations of the proof page of L13571. The integer
  comparisons behind $1-h(4/7)>1/68$ and $>1/100$, behind clause (e)
  of L13573 and behind $1-h(3/5)>1/35$ and $1-h(5/8)>1/22$. On every
  cell with $1\le K\le A\le10$ and on the cells $(31,3)$, $(65,2)$
  and $(88,87)$: the bounds for the size of a cell, the injectivity
  of the carry, the rules for products, rotations and powers, the
  depth of a power, the orbit of a closing word and, up to length 8,
  the product identity. The orthogonality identities, exactly, where
  the conductor is at most 64.
- `crossing` and `half_counts`: part 2 of L13571. Every word of the
  even strip cells up to length 20 has a rotation in the slice
  (166860 words), with the size of the slice and $H\le AJ$; $H=J=0$
  on the 24 even strip cells up to length 40; and the count of the
  13387581 even strip cells up to length 30000, on which no word
  closes because every start up to 10000001 descends below itself
  and the product bound excludes a larger least element. The first
  line of the output gives these counts and the largest ratio $K/A$
  of the grid.
- `fences`: L13572. The least elements that the product bound allows
  and the cycles found below them (the lines `minima`), the counts
  10, 0, 3 and 11 that follow at seven multiples of each base cell up
  to 1001, the slice at the cofactor 5, the lower bound of clause (b)
  on the deep cells, and five more cofactor counts.
- `pins`: L13573, on the 131341 cells of the line `pin`: every cell
  with $1\le K\le A\le512$ and thirteen larger ones. The list
  `[(1, 1)]` in that line is the list of the cells where the
  closing text's clause (f) fails.
- `blocks`: the two-run words of L411, on 3175 pairs of adjacent
  Christoffel words; no claim of this folder.
- `mirror`: L13574. Enclosures of $\kappa$, $\kappa_1$, $\alpha_*$,
  $E_1$, $E_5$, $E_{17}$ and of $1-h(4/7)$, $1-h(3/5)$, $1-h(5/8)$
  (the nine lines `interval`), the kernel bound, the identity and its
  pinned form on sampled cells for the three cycles, the count at
  $t=400$, and the cells at $t=10^6$ (the last three lines).

## The second reader's program

    python3 -I -B -S wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/refcheck.py

A few seconds. It prints 12 lines:

    cycles 5 [(1, 3, 1), (5, 2, 1), (19, 5, 3), (23, 5, 3)]
    cycles 1 [(1, 2, 1)]
    cycles -1 [(1, 1, 1), (5, 3, 2), (17, 11, 7)]
    mirror 1000000 546 77663173541341 49000007003822 7000000
    mirror 2000003 567 310653604106265 196000602004431 14000021
    classes 1222 47 [0, 21]
    classes 112221122211222 2428309 [0]
    classes 111122222222122 19205525 [0, 708588]
    classes 11111111122222222222222 43295774645 [0]
    classes 112122221121222211212222 267326277407 [0]
    classes 122212221222122212221222 4115616974623 [0, 18596183472, 29386561536, 46438023168, 73383542784, 115964116992, 1555124262837]
    all assertions passed

Its parts: `phase` (L13571: the rules on every word up to length 12,
orthogonality at four moduli, powers up to the exponent 10011, and
the size of an atom at the cell $(50010,30006)$); `fence_pin` (L13572
and L13573: the cycles below the caps 28, 5 and 35 by a finite return
map, thirteen cofactor counts, the caps and clause (c) on every cell
with $1\le K\le A\le600$, and the closing count at five cells, among
them $(1,1)$ and $(12,8)$); `mirror` (L13574: the enclosures, the
identity as an equality of integers, all words of the cell
$(13,9)$, and the construction at $t=400$, 4211, $10^6$ and
2000003); and `class_scan`, which belongs to the fifth item of the
second report.

## The scripts of the working notes

The entry point runs them from `assets/focused_readings/`, with the
arguments of the notes' run log, and looks for the lines that the
pages quote:

- `certs.py`: `K1-K6 hold (exact)`; K1 and K2 are the comparisons of
  Lemma 2.2 of the proof page of L13571, K3 and K4 those of clause
  (e) of L13573. Its displays
  `1 - h2(4/7)      = 0.0147718640` and the like are rounded to
  ten places, and the readers' enclosures above are the exact form.
- `misc_exact.py`: the lower bounds of L13572 at $(486,306)$ and
  $(62,36)$, and the largest ratios of clause (c) of L13573 for
  $A\le300$, printed to six places: 0.996271 at $(233,147)$ on cells
  of positive conductor, and 0.998896 at $(84,53)$ on those with
  $K<A$.
- `shadow_check.py`: the identity of L13574 on 3000 random words, its
  real form on 2000 and the pinned form on 4800, with no failure. It
  samples the cycle through 1 only for the pinned form.
- `pin_census.py 300 400 20000`: clause (c) of L13573 on the 45150
  cells with $A\le300$, with the ratio 1 at $(1,1)$. The script also
  prints a census of closing counts and a scan of sectors. Those
  parts rest on a run of the notes which verified that every start
  up to $10^7$ reaches a known cycle; the script of that run is not
  kept, no proof here uses it, and the entry point does not check
  those lines.
- `brute_census.py 24` (not with `--quick`): the carry is injective
  on every cell with $2\le A\le24$ and $1\le K\le A-1$, and no word
  closes on the 16 strip cells there.
- `fence_check.py` (not with `--quick`; about a minute):
  $c(\Delta/5)=10$ and $H=0$ on the cells $(5r,3r)$ for
  $r=1,\dots,10$, and the cofactor counts 54, 80, 31, 38 and 43.

## What is not checked

No nontrivial cycle of the shortcut map is known, so no equivalence
of L13571 can be met on one: the runs test the foundations, the
slice, the integer comparisons and that no word closes on the strip
cells they reach. The asymptotic statements, the fence of L13572 for
all large even $r$ and the cells of L13574 for all large $t$, rest on
the proofs; the runs test their steps and some cells. On the largest
cells of L13574 the kernel is not summed, and the lower bound comes
from counting the words that the proof pins. The hypothesis of clause
(b) of L13573, that every positive integer up to a cutoff reaches 1,
is not checked here.
