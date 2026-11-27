---
name: diophantine_s_unit
desc: |
  S-unit equations, multiplicative groups, gcd estimates, and height methods,
  with foundational reading and growing-parameter transfer questions.
tags: []
sources: []
created: 2026-07-25T02:26:23Z
updated: 2026-11-25T05:30:46Z
---

# diophantine_s_unit

***

Sources in this subject are cataloged individually:

- [[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|bugeaud_corvaja_zannier_2003_gcd_upper_bound]]
- [[corvaja_zannier_2005_height_sunit_points/_index|corvaja_zannier_2005_height_sunit_points]]
- [[corvaja_zannier_2005_ens/_index|Corvaja–Zannier (2005), Ann. Sci. ENS: Theorem 3, S-unit points tending to 0 at a fixed place on which an algebraic-coefficient power series vanishes lie in finitely many cosets on which it vanishes; distinct from the Monatshefte height paper]] (claims checked; proofs not verified).
- [[stewart_2013_divisors_lucas_lehmer/_index|stewart_2013_divisors_lucas_lehmer]]
- [[abouzaid_2006_jtnb/_index|Abouzaid (2006): corrected small-index Lucas and Lehmer defective-pair tables]] (claims checked; proofs unverified).
- [[evertse_1984_sums_of_s_units/_index|evertse_1984_sums_of_s_units]]
- [[evertse_gyory_1988_weighted_unit_equations/_index|evertse_gyory_1988_weighted_unit_equations]]
- [[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group]]
- [[evertse_2004_multiplicative_group_subspaces/_index|evertse_2004_multiplicative_group_subspaces]]
- [[levin_2019_gcd_vojta_blowups/_index|levin_2019_gcd_vojta_blowups]]
- [[gyory_yu_2006_s_unit_decomposable_form_bounds/_index|Győry–Yu (2006): completely explicit effective height bounds for the solutions of S-unit equations and decomposable form equations, named as background by two leads]] (claims checked for the main statements, proofs unread; publisher PDF held).
- [[shorey_1980_greatest_prime_factor/_index|Shorey (1980): an effective lower bound on the greatest prime factor of ax^m + by^n for fixed a, b, n, cited by L372's citation audit and L526's mixed-exponent wall]] (claims checked: Theorem and Corollary read on the page images, proof not read; journal scan held, no text layer).
- [[de_weger_1987_exponential_diophantine_lattice_reduction/_index|de Weger (1987): algorithms finding all solutions of 0 < x − y < y^δ and of x + y = z in integers composed of fixed primes, by Gelfond–Baker bounds reduced with the L³ lattice basis reduction algorithm; the paper in which the carded 1989 tract says its Chapter 5 results were published]] (claims checked, no proof read; publisher's PDF read).
- [[verger_gaugry_2026_divergent_trajectories_sunits/_index|Verger-Gaugry (2026): a Bennett–Billerey S-unit theorem applied to the wave-minima of a hypothetical divergent Collatz orbit, giving infinitely many generated primes when the wave heights are bounded]] (claims checked, proof not verified; arXiv v1 read, journal venue's refereeing unconfirmed).

## Effective short equations and prime-power sums

[[bajpai_bennett_2024_effective_sunit_equations/theorem_1|Bajpai–Bennett's
five-term theorem]] gives an effective projective-height bound under fixed
coefficient, nondegeneracy, and place-count hypotheses. Common S-unit scaling
must be removed before treating it as an absolute size restriction. A useful
attack question is whether a parity-word equation admits a short normalized
representation with those hypotheses, or whether its structure permits an
extension beyond them.

[[tijdeman_wang_1988_sums_products_prime_powers/theorem_4|Tijdeman–Wang's
prime-power representation result]] provides a concrete comparison for short
sums involving powers of two and three. Its integer-exponent and unordered-sum
conventions matter when comparing a word formula. Separately,
[[stewart_1975_greatest_prime_factor/theorem_2|Stewart's cyclotomic
prime-factor bounds]] apply to fixed bases at prime or twice-prime indices.
To use such a divisor bound in an exclusion, identify the relevant factor and
the additional arithmetic reason that its large divisor would be impossible.

## Foundations and growing-parameter questions

[[hindry_silverman_2000_diophantine_geometry/_index|Hindry–Silverman]]
provides height and arithmetic-geometric foundations;
[[edixhoven_evertse_1993_diophantine_approximation/_index|Edixhoven–Evertse]]
locates Subspace Theorem and height methods. The book cards record orientation
reading, not theorem verification. A useful first application fixes the field,
places, dimension, forms, and height, then classifies the exceptional subspaces.
For orbit families of increasing length, dependence on dimension and on the
number of terms is an additional uniformity question. Ineffective finiteness
and an executable cutoff are different conclusions.
