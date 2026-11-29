---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence
desc: |
  Exact checks of the steps in the proof of the few-circuit finiteness:
  the identities and size bounds on blocks of consecutive runs, the two
  families that bound the coefficient from below, the cycle identity and
  the least element on cycles of related maps, the constants, and two
  controls.
tags: []
sources: []
created: 2026-11-29T10:34:35Z
updated: 2026-11-29T12:42:37Z
---

# theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|..]]

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/_index|verify/]]: Independent verification records for L13499: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted as a theorem conditional on a published theorem read with its
constant positive), the record L13499's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py

The full run takes about a second; `--quick` uses shorter ranges. Exit
status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. Blocks of 2, 3, 4 and 6 consecutive maximal odd runs, from every odd
   start from 3 to `2^15 - 1` and from 2000 random odd starts of 20 to
   200 bits,
   73,532 blocks in all: every stretch between runs is a gap of even
   terms with toll `2^G - 1`; the hop identity; the partial sums of the
   vector Z and its total; the formula for N; and the size bounds of
   Section 2 of [the proof](../_proof.md).
2. The two families of the proof's Section 8: `z = 2^a - 1` for
   `a = 1..40`, and the two-run family for `d_0 = 2..6`, with
   `D_2(z) - h(z) > d_0 log2 3 - 1`.
3. The cycle identity and the bound for the least element, in the form
   `x_min < q (120 / ln 2) K^(143/10)`, on every cycle of the maps
   `x -> (3x + q)/2` for q in 1, 5, 7, 11, 13 through starts below 4000
   whose elements are prime to q. The bound cannot fail on these cycles,
   whose least elements lie at least a factor `2^7` below it, so it
   checks the direction of the formula, not (L), which the proof
   derives from L328.
4. The constants of the bound for the least element, and the value
   `1 / ln(log2 3)` that [the card](../_index.md) prints outside the
   claim's statement.
5. A control with integrality dropped: the rational cycles of the words
   `1^k 0 1 0^(n-k-2)` have two circuits, a first run of depth k and bit
   height below 2, so claim (i) fails for them at `r = 2`, and K grows
   while m stays 2.
6. A control with the odd-run identity dropped: a map affine on residue
   classes modulo 30 has, for `k = 1..29`, a cycle with one circuit and
   `k + 1` odd elements.

**What is not checked.** Evertse's theorem and L328 are inputs and are
not rerun. The finite checks accompany the proof and do not replace it.
