---
name: theory/g2_divergence/L13534_squared_log_even_step_floor/evidence
desc: |
  Exact checks for the squared-logarithm floor: the identity of a
  segment on real orbits, the grid, the pairs of approximants and
  their sizes on pseudo-random polynomials by exact linear algebra,
  every numerical inequality of the proof, two controls, counts at
  computable sizes, and the deterministic steps of the remark on the
  reach of the argument. The claim starts at 2^1000 steps and cannot
  be tested.
tags: []
sources: []
created: 2026-12-02T00:13:26Z
updated: 2026-12-02T02:24:18Z
---

# theory/g2_divergence/L13534_squared_log_even_step_floor/evidence

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|..]]

[[theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/main.py

Exit status 0 means every check passed. The run takes a few seconds;
`--quick` shortens the last range. Integer and rational arithmetic is
exact, and the logarithms are in ball arithmetic at 300 bits.

**What is checked.**

1. **Lemma 1.1** on every start below `2^10` and every `N <= 60`, in
   exact rationals.
2. **The grid** of section 3 on pseudo-random positions, with a small
   mesh: the multiplier, the labels, the residuals and the
   coefficients.
3. **Lemmas 2.2 and 2.3** on pseudo-random polynomials, at two orders,
   by exact linear algebra: the least degree of a pair, its greatest
   common divisor, the reduced pair, the dimension of the pairs of the
   complementary degree, and the determinant. The bases of Cramer's
   rule are integral within the bound of the proof.
4. **Lemma 2.4** on the same pairs: the 2-adic valuation, the
   denominator and the size of the value at `(2/3)^d`.
5. **The numbers of section 2**, in ball arithmetic.
6. **The numbers of section 3** at `log2 N >= 1000`.
7. **Section 4**: the constant of the intervals, the identity of the
   sum, and Lemma 4.1 on real orbits.
8. **Two controls.** The start `-3` has two even terms for ever and
   the sum of Lemma 1.1 is 0 for it. The start `2^N - 1` has no even
   term among its first N.
9. **Sizes that can be computed, as data**: on every start below
   `2^16`, the least number and the least share of even terms among
   the first `5 (1 + b(n))`, and the elementary bound at that length.
10. **Where the floor starts to say something**: for `U = 2^1000` it
   passes `1.505 log2 t` between `t = 2^1340` and `t = 2^1350`.
11. **The steps of Proposition 7.1**, in exact rationals, on windows of
   length 32 to 3000 and pseudo-random grids: the count of the
   integers far from a grid of the mesh, the passage from the mesh to
   any grid, and the numbers of the proof.
12. **Lemma 7.2 for a spacing above the window**, on pseudo-random
   windows with one member in each eighth; and the height bound of
   Corollary 7.3 on real orbits.
13. **A pseudo-random set, as data**, with the constant 100 in place
   of 1200: at `N = 4000`, every one of 2000 grids leaves at least 16
   members of its window at distance at least a quarter of its
   spacing.

**What the run cannot show.** Clause (a) says that certain data do not
exist; the run checks the steps of its proof on data that do not
satisfy its hypotheses, and no data that do are known. Clause (b)
starts at `2^1000` steps. The set of Proposition 7.1 exists by a count
of probabilities and is not computed: checks 11 and 12 test the
deterministic steps, and check 13 shows the mechanism at one size with
a smaller constant. The finite checks accompany the proof and do not
replace it.
