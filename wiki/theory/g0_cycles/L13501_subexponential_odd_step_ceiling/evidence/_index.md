---
name: theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence
desc: |
  Certified arithmetic for the subexponential ceiling: the constants 530
  and 1070, the thresholds against the published ceiling, two controls,
  and the exhaustive finite checks of the remark at m = 92.
tags: []
sources: []
created: 2026-11-29T10:34:35Z
updated: 2026-11-29T10:34:35Z
---

# theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|..]]

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py

The full run takes under a second; `--quick` shortens one range. Exit
status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The constants of the segment bound in [the proof](../_proof.md):
   those of the case `M >= e^190`, those of the case below it, and the
   bound of the first case against `530 M / ln(2 + M)` at sample values
   of M from `e^190` to `e^20000`.
2. The ceiling: `2 + 7 ln 3 + 1060 < 1070`, and
   `ln m ln(m + 2) <= m` for `m = 1..10^5`.
3. The numbers [the claim](../_index.md) prints against the ceiling of
   Simons and de Weger: the values at `m = 92`, the thresholds 2323 and
   2324, and the comparison at sample values of m.
4. A control with integrality dropped: on the rational cycles of the
   words `1^k 0 1 0^(n-k-2)`, one circuit more than doubles the bit
   height for every `k >= 5`, while m stays 2 and K grows.
5. A control with the odd-run identity dropped: a map affine on residue
   classes modulo 30 has cycles with one circuit and `k + 1` odd
   elements for `k = 1..29`.
6. The remark of the proof's Section 5. For each of the five pairs
   `(h, b)` of its lemma and every depth and gap, the least odd u that
   would give more than b odd terms in two runs exceeds `2^(h - d)`;
   the pairs tested number 15050, 44980, 125426, 335830 and 875926. The
   same test is compared with direct iteration over every odd z with
   `z + 1 <= 2^14`: it passes at the largest two-run depth found there
   and finds a true violation one below it. Then the chain of cutoffs,
   the total 1919, and the exact comparison that gives
   `K < 52890793184393570555`.

**What is not checked.** L13500, L328, the published theorem behind
L13500 and the two published statements of the remark are inputs and
are not rerun. In check 6 the exhaustive test is the proof of the
remark's lemma. The other finite checks accompany the proof and do not
replace it.
