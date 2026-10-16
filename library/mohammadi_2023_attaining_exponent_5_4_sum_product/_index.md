---
name: mohammadi_2023_attaining_exponent_5_4_sum_product
title: "Mohammadi–Stevens (2023): Attaining the exponent 5/4 for the sum-product problem in finite fields"
desc: |
  For A in a field of characteristic p != 2, with |A| << p^(1/2) when p > 0,
  the larger of |A +- A| and |AA| is at least about |A|^(5/4), improving the
  exponent 11/9. Context for the exponential-sums shelf: the sum-product
  line behind the Bourgain-Glibichuk-Konyagin bounds over small subgroups.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:53:40Z
---

# Mohammadi–Stevens (2023): Attaining the exponent 5/4 for the sum-product problem in finite fields

[[_index|..]]

[[mohammadi_2023_attaining_exponent_5_4_sum_product/mohammadi_2023_attaining_exponent_5_4_sum_product.pdf|mohammadi_2023_attaining_exponent_5_4_sum_product.pdf]]: ...

***

Mohammadi, Ali and Stevens, Sophie, Attaining the exponent 5/4 for the
sum-product problem in finite fields. Int. Math. Res. Not. IMRN (2023),
3516--3532. The held PDF is the preprint arXiv:2103.08252v3 (2 April 2021),
not the journal version. The arXiv record
(https://arxiv.org/abs/2103.08252, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

Theorem 2 states that for a field F of characteristic p not equal to 2 and A a
subset of F with |A| << p^{1/2} when p > 0, max{|A +- A|, |A * A|} >> |A|^{5/4}
up to logarithmic factors, and that the bound holds for all four combinations of
sum or difference set with product or ratio set. This improves the exponent 11/9
of Rudnev, Shakan and Shkredov (quoted as Theorem 1, valid for |A| < p^{36/67})
by exactly 1/36, since 5/4 = 11/9 + 1/36, and it improves on the threshold
exponent 6/5 (epsilon = 1/5) obtained by Roche-Newton, Rudnev and Shkredov. The
method keeps the double-counting argument of Rudnev, Shakan and Shkredov, which
had already replaced the operator (eigenvalue) method with incidence geometry,
but bounds mixed additive and multiplicative energies instead of each energy
separately, using Rudnev's regularisation technique as recorded by Xue and the
Stevens-de Zeeuw point-line incidence bound in positive characteristic. The
authors remark that the p-constraint |A| << p^{1/2} could likely be relaxed for
the difference and ratio variants using a Plunnecke-Ruzsa type result in place
of their Lemma 1, but they do not optimize it.

Source: <https://arxiv.org/abs/2103.08252v3>.

**Results.**

- Theorem 2: For F of characteristic p != 2 and A subset of F with |A| <<
  p^{1/2} when p > 0, max{|A +- A|, |A * A|} >> |A|^{5/4} up to logarithms,
  for all four choices of the two binary operations.
- Theorem 1 (quoted): Rudnev, Shakan and Shkredov: for A subset of F_p^* with
  |A| < p^{36/67}, max{|A + A|, |A A|} >> |A|^{11/9} up to logarithms.

## Bears on

**Bears on.** Context on the
[[number_theory_exponential_sums|exponential-sums shelf]], not a consumed
result. The
[[bourgain_glibichuk_konyagin_2006_exponential_sums_prime_fields/_index|Bourgain–Glibichuk–Konyagin]]
bounds for exponential sums over multiplicative subgroups of F_p of order at
least p^delta come from a sum-product theorem in F_p, and
[[kowalski_2024_exponential_sums_small_subgroups/_index|Kowalski (2024)]]
gives an account of that proof; this paper raises the sum-product exponent for
sets below p^{1/2} to 5/4. It proves no exponential-sum bound, and its theorem
concerns an arbitrary set in a field, so it says nothing directly about a
subgroup or about a composite modulus such as 2^A - 3^K. On the corpus side,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|L528's ladder-slicing lead]]
names short exponential sums over ⟨2⟩ modulo 2^A - 3^K as the one place the
sum-product circle could beat its generic threshold, and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
records the complete-sum subgroup bodies, Bourgain–Glibichuk–Konyagin among
them, as dead below D^{3/4} at its conductors, where interval length and not
subgroup size is the obstruction. This paper addresses neither obstruction, and
no lead or claim consumes it.
