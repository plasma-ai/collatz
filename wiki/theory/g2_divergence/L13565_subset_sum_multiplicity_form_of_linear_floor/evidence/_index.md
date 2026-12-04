---
name: theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/evidence
desc: |
  Exact checks of the proof of L13565: the product formula for the
  values T^i(n) + 1, clause (a) with the largest multiplicity computed
  for small starts and lengths, the distinct sums of the first values,
  the count of bad boundaries and the bound at good ones, and the case
  with no even step. The theorem in print behind clause (b) is not
  tested; the counts it bounds are printed for h up to 20.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/evidence

[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|..]]

[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/evidence/main.py

The run takes about 8 seconds, about 4 with `--quick`. Exit status 0
means every check passed. All arithmetic is exact, in integers and
fractions.

**What is checked.**

1. The product formula (1.1), `y_i = gamma_i (y_0 + S_i)` with
   `gamma_i = 3^(i - E_i) / 2^i`, for every start `n < 2^10`
   (`n < 2^7` with `--quick`) and `i <= 60`.
2. Clause (a): `3 (n + 1) 3^N M_N(n) >= 4^N`, with `M_N(n)` computed
   by adding one value at a time, for `1 <= n <= 60` and `N <= 18`
   (`n <= 20`, `N <= 14` with `--quick`). The largest value met is
   `M_18(2) = 19224`.
3. Section 4, on the starts `n = 2^s a - 1` with a odd below `2^6`
   and `s = 10, 14` (`s = 10` with `--quick`), for every `N <= 24`
   with `1 <= m <= 12`: the `2^m` sums of the first m values are
   distinct, the remainders R lie between 0 and
   `(3/2)(3^(E_m) - 1)`, and the leading sums are at least `2^(1-m)`
   apart. 1,253 prefixes in the full run.
4. Section 5, for every start `n < 2^10` (`n < 2^7` with `--quick`)
   and `N = 80`: at most `4 E_N` boundaries are bad, and at every
   good boundary the earlier values add up to less than `8 y_i`.
   Also `(8/9)^4 > 16/27` and `15 (2/3)^7 <= 1`.
5. With no even step, `n = 2^N - 1` and `N <= 16`: the values are
   `y_0 (3/2)^i` and `M_N(n) = 1`.
6. The constants of clause (c): `(4/3)^7 < 2^6` and `3/8 >= 1/4`.

**Data, not a check.** The run prints `A_h`, the largest number of
masks of length h whose binary sum of the powers `(3/2)^j` lies in
one closed interval of length 8:

| h | `A_h` | `A_h^(1/h)` |
| --- | --- | --- |
| 4 | 15 | 1.9680 |
| 8 | 64 | 1.6818 |
| 12 | 210 | 1.5614 |
| 16 | 661 | 1.5006 |
| 20 | 2116 | 1.4665 |

The theorem in print gives `A_h <= q^h` for large h, for each
`q > 4/3`. The table is consistent with that and proves nothing
about it.

**What is not checked.** Theorem 1.5 of Shmerkin's paper, on which
clause (b) and one implication of clause (c) rest; clause (b)
itself, whose h is not computed; and (LF).
