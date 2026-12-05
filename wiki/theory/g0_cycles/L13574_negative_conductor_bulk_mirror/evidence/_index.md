---
name: theory/g0_cycles/L13574_negative_conductor_bulk_mirror/evidence
desc: |
  Where the checks of L13574 are: the programs are filed with L13571
  and run by its entry point. The parts that test the false mirror
  are the function mirror of each reader's program and the scripts
  shadow_check.py and certs.py of the working notes.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13574_negative_conductor_bulk_mirror/evidence

[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|..]]

***

This claim has no program of its own. Its checks are parts of the
programs filed with
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/_index|the evidence of L13571]],
which gives the commands, the run times and what each run prints.
From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The run takes about two minutes. The parts that test this claim, all
in exact integers, fractions and rational enclosures of logarithms:

- **The first reader's program**, `audit.py`, function `mirror`,
  with `rates`, `kernels` and `period`. It encloses $\kappa$,
  $\kappa_1$, $\alpha_*$, $E_1$, $E_5$ and $E_{17}$ between
  rationals (the lines `interval` of its output, in units of
  $10^{-10}$) and checks that each $E_y$ is above $\alpha_*$ and that
  $E_1>0.58$. It checks the kernel bound of Lemma 1.2 at a rational
  point for $q=3,9,\dots,729$. For each of the three cycles it reads
  the cycle word from the map, and checks the identity of Lemma 2.1
  modulo the conductor and the centered bound of Lemma 2.2 on
  sampled middle words of eight cells, on powers of the cycle word,
  and on all words of the cell $(8,6)$, of which at least an eighth
  must have a small fixed point. At $t=400$ it checks the properties
  of Lemma 4.1 and the inequality of Lemma 4.2 with exact
  factorials; at $t=10^6$ it checks the properties and that the cell
  lies in the reflected window, and prints, for $y=1$, 5, 17, the
  numbers $i$, $A$, $K$ and $m$ (its last three lines).
- **The second reader's program**, `refcheck.py`, function `mirror`,
  with `kernel`. It encloses the same constants by another series.
  For each cycle it checks (2.1) as an equality of integers and the
  centered bound on all words of the cell $(13,9)$, with two choices
  of the exponents; the share of words with a small fixed point; the
  properties of Lemma 4.1 at $t=400$, 4211, $10^6$ and 2000003, and
  the conditions (4.1) at the last three (at $t=400$ the second
  condition is not asked, and the properties are checked directly);
  Lemma 4.2 with exact factorials at the first two; and, at the last
  two, that the lower bound (4.2) exceeds
  $10^5A^4q^{\alpha_*}$ inside the reflected window. It prints the
  cells for $y=17$ (its lines `mirror`). It also checks the first
  reader's example for the centered distance, the residue
  $2817/473$, and the word of the research page on cells of positive
  conductor.
- **Scripts of the working notes.** `shadow_check.py` checks the
  identity for the cycles of both signs on 3000 random words, and
  the centered bound for the fixed point 1 on 4800 words; `certs.py`
  prints $\alpha_*$ and the three exponents to five places.

**What is not checked.** The claim is about all large $t$; the runs
check its steps and four values of $t$. On the large cells neither
program sums the kernel over the cell: the lower bound is the
proof's count of pinned words, checked in its parts.
