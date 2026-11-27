---
name: theory/g0_cycles/L8689_unrestricted_prime_matched_norm/_refutation
desc: "A prime-degree minimum-five height-one word can have a foreign norm factor."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8689_unrestricted_prime_matched_norm/_refutation

The retained exact word has $K=61,E=100$, with positive letters and a
height-one profile. Its word, profile and minimum are in
`research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/assets/witnesses.json`,
under `foreign_factor`. They reconstruct

$$D=1140477125402580790953819905773,$$
$$C=5951915663921567306407129939259,$$
$$\operatorname{core}_6(N(F))=
104598576060437381884451493117660828737.$$

All cyclic source values are at least five. At $p=13$,
$\operatorname{ord}_{61}(13)=3$, and

$$v_{13}(D)=1,\qquad v_{13}(C)=0,\qquad v_{13}(N(F))=3.$$

The common foreign polynomial factor of $X^{61}-2$ and $F$ modulo 13
is $X^3+3X+5$. The matched root is not a zero because $13\nmid C$.
The [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact evidence recomputes the word numerator, all source values, resultant and modular factor]],
rather than trusting these saved integers.

This refutes the statement with no Frobenius-order restriction. The full
$D$ does not divide this norm, so it does not refute
[[theory/g0_cycles/L8675_matched_binomial_supplier/_index|the supplier restricted to the divisible-norm branch]].
It also makes no assertion about an ordinary integer cycle: this source is rational.
