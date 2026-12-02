---
name: theory/g2_divergence/L13534_squared_log_even_step_floor/evidence
desc: |
  Exact checks for the squared-logarithm floor: the identity of a
  segment on real orbits, the grid, the pairs of approximants and
  their sizes on pseudo-random polynomials by exact linear algebra,
  every numerical inequality of the proof, two controls, and counts at
  computable sizes. The claim starts at 2^1000 steps and cannot be
  tested.
tags: []
sources: []
created: 2026-12-02T00:13:26Z
updated: 2026-12-02T00:13:26Z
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

**What the run cannot show.** Clause (a) says that certain data do not
exist; the run checks the steps of its proof on data that do not
satisfy its hypotheses, and no data that do are known. Clause (b)
starts at `2^1000` steps. The finite checks accompany the proof and do
not replace it.
