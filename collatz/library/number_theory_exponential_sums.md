---
name: library/number_theory_exponential_sums
desc: |
  Exponential and character sums over small multiplicative subgroups of
  residue rings: the Bourgain-Konyagin-Shparlinski coset distribution
  estimates, the Bourgain-Varju / Salehi Golsefidy-Varju expansion theorems
  (spectral gaps uniform in the modulus), Maynard's restricted-digit primes,
  and Kowalski's expository proof of the Bourgain-Glibichuk-Konyagin bounds
  over very small subgroups (the BGK original is reference-only).
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-09-05T00:00:00Z
---

# library/number_theory_exponential_sums

***

Sources in this subject are cataloged individually:

- [[library/bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|bourgain_konyagin_shparlinski_2012_cosets_small_subgroups]]
- [[library/shparlinski_2014_exponential_functions_prime_power/_index|Shparlinski (2014): upper bounds on the number of m in an interval with a g^m in a prescribed interval modulo p^α, (MN)^{1/3+o(1)} for MN < q^{3/2} (Theorem 1) and M^{1−γ/(4η²)} log N (Theorem 2), from Korobov's 1972 bounds, applied to the exponential pseudorandom number generator; the prime-power paper L528's korobov_repetend_reformulation route reconstructed]] (claims checked: Theorems 1–4 and Corollary 5; publisher's PDF held).
- [[library/garaev_2018_steklov/_index|Garaev (2018): subgroup elements in arithmetic progressions mod p; Theorem 1's asymptotic for |x_0 G ∩ I| with error term R and Theorem 2's short-interval bound p^{1/3 − 1/390 + o(1)} for x^d = λ mod p]] (claims checked in the held Russian original; English translation not inspected; proofs not read).
- [[library/bourgain_varju_2010_expansion_sld/_index|bourgain_varju_2010_expansion_sld]]
- [[library/salehi_golsefidy_varju_2012_expansion_perfect_groups/_index|salehi_golsefidy_varju_2012_expansion_perfect_groups]]
- [[library/maynard_2016_primes_restricted_digits/_index|maynard_2016_primes_restricted_digits]]
- [[library/erdos_mauduit_sarkozy_1998_missing_digits_residue_classes/_index|Erdős–Mauduit–Sárközy (1998): the integers up to N with all base-g digits in a t-element set D are well distributed in the residue classes modulo m for ((g − 1)g, m) = 1 and m < exp(c_1 (log N)^{1/2}) (Theorem 1), with a prime modulus every class is met for (Theorem 2), small moduli where a class is missed (Theorem 3), a z-free count (Theorem 4) and a member of W_D(N) with a large prime-power divisor (Theorem 5); the foundational missing-digit result L568's digit_fiber_count_estimate lead names]] (claims checked: Theorems 1–5; publisher's PDF held).
- [[library/kowalski_2024_exponential_sums_small_subgroups/_index|kowalski_2024_exponential_sums_small_subgroups]]
- [[library/bourgain_glibichuk_konyagin_2006_exponential_sums_prime_fields/_index|bourgain_glibichuk_konyagin_2006_exponential_sums_prime_fields]]

## Foundations and transfer questions

Read [[library/davenport_1980_multiplicative_number_theory/_index|Davenport]]
for classical character methods and
[[library/iwaniec_kowalski_2004_analytic_number_theory/_index|Iwaniec–Kowalski]]
for a wider analytic toolkit. For structure-sensitive estimates, compare
[[library/tao_vu_2006_additive_combinatorics/_index|Tao–Vu]],
[[library/tao_2012_higher_order_fourier/_index|higher-order Fourier analysis]],
and [[library/tao_2006_structure_randomness/_index|the structure/randomness
survey]]. These are reading maps with no newly verified theorem imports.

A Collatz application should identify an actual residue set or weighted sum,
its ambient group and modulus, and the correlations that would obstruct the
desired estimate. A theorem for a multiplicative subgroup does not automatically
apply to a trajectory-selected subset of that subgroup. The bridge question is
whether the arithmetic restrictions supply enough invariance, small doubling,
or controlled correlations for one of these methods.
