---
name: maynard_2020_primes_arithmetic_progressions_large_moduli_i
title: "Maynard (2020): Primes in arithmetic progressions to large moduli I: Fixed residue classes"
desc: |
  Mean value theorems for the primes in one fixed residue class, summed over
  moduli beyond x^(1/2) that have a factor of convenient size and reaching
  moduli up to x^(11/21); claims checked. Context for the supplies of primes
  with large ord_p(2) that L315's conditional-routes market and L568's
  dlog-avoidance lead ask for; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-12-24T20:54:21Z
---

# Maynard (2020): Primes in arithmetic progressions to large moduli I: Fixed residue classes

[[_index|..]]

[[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_2|corollary_1_2]]: For 0 < delta < 1/42 and 0 < eta < (1-42 delta)/4, the absolute errors for
primes in a fixed class a, summed over moduli q <= x^(1/2+delta) coprime to
a that have a divisor in an explicit window, are O(x/(log x)^A).

[[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_3|corollary_1_3]]: For 0 < delta < 1/55, A > 0 and Q <= x^(1/2+delta), all but at most
18 delta Q phi(a)/a moduli q in [Q, 2Q] coprime to a satisfy
pi(x;q,a) = (1 + O((log x)^(-A))) pi(x)/phi(q).

[[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_4|corollary_1_4]]: For a fixed integer a and eps > 0, the absolute errors for primes in the
class a, summed over q_1 <= x^(1/21) and q_2 <= x^(10/21-eps) both coprime
to a with modulus q_1 q_2, are O(x/(log x)^A) for every A > 0.

[[maynard_2020_primes_arithmetic_progressions_large_moduli_i/theorem_1_1|theorem_1_1]]: For a fixed integer a and moduli q_1 q_2 with q_1 <= Q_1 and q_2 <= Q_2
coprime to a, the absolute errors in the prime count in the class a sum to
O(x/(log x)^A) whenever Q_1 Q_2^2, Q_1^12 Q_2^7 and Q_1^20 Q_2^19 lie below
x^(1-100 eps), x^(4-100 eps) and x^(10-100 eps).

***

James Maynard, Primes in arithmetic progressions to large moduli I: Fixed
residue classes. Mem. Amer. Math. Soc. 306 (2025), no. 1542. DOI:
10.1090/memo/1542. arXiv:2006.06572. The copy read for this card is
arXiv:2006.06572v2 (5 Apr 2021). The arXiv record names arXiv's non-exclusive
distribution license (arXiv:2006.06572), every other right reserved.

Theorem 1.1 bounds the sum of absolute errors |pi(x; q, a) - pi(x)/phi(q)|
over moduli q = q_1 q_2 with q_1 <= Q_1, q_2 <= Q_2 and (q_1 q_2, a) = 1,
subject to the size constraints Q_1 Q_2^2 < x^{1-100 epsilon}, Q_1^{12} Q_2^7 <
x^{4-100 epsilon} and Q_1^{20} Q_2^{19} < x^{10-100 epsilon}, for a fixed
integer residue a. Corollaries 1.2 and 1.4 deduce Bombieri-Vinogradov-type
bounds for moduli q <= x^{1/2+delta} possessing a divisor in a prescribed range
and for products q_1 q_2 with q_1 <= x^{1/21} and q_2 <= x^{10/21-epsilon},
reaching moduli up to x^{11/21-epsilon}; Corollary 1.3 shows that for
Q <= x^{1/2+delta} with 0 < delta < 1/55 all but at most 18 delta Q phi(a)/a
moduli q in [Q, 2Q] coprime to a admit the expected prime count, so for
instance 99% of moduli in [Q, 2Q] coprime to a are fine when
Q <= x^{1/2+1/2000}. The method extends the
Bombieri-Fouvry-Friedlander-Iwaniec circle of techniques with
amplification-inspired ideas and Zhang/Polymath refinements, ultimately using
Kuznetsov trace formula bounds for sums of Kloosterman sums and Weil/Deligne
style algebraic-geometry estimates.

Source: <https://arxiv.org/abs/2006.06572v2>.

**Read status.** Claims checked: Theorem 1.1 and Corollaries 1.2-1.4
(pp. 3-4) and the deductions of the corollaries from Theorem 1.1 (Section 4,
pp. 9-10) were read clause by clause on the printed pages. The proof of
Theorem 1.1 (Sections 7-20, pp. 12-101) was read for structure only, except
the proof of Lemma 10.2, read in the TeX source for its definition of the
coefficients alpha_d and beta_d; Part III cites that lemma as
[May1, Lemma 9.2]. The statement of the classical
Bombieri–Vinogradov theorem in (1.2) on p. 2 was also checked
against the preprint.

**Results.** Labels and pages are those of v2.

- [[maynard_2020_primes_arithmetic_progressions_large_moduli_i/theorem_1_1|Theorem 1.1]]
  (p. 3): the averaged absolute-error bound over moduli q_1 q_2 under the size
  conditions (1.3)-(1.5).
- [[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_2|Corollary 1.2]]
  (p. 3): the same bound over moduli q <= x^(1/2+delta) with a divisor in an
  explicit window, for 0 < delta < 1/42.
- [[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_3|Corollary 1.3]]
  (p. 3): for 0 < delta < 1/55 and Q <= x^(1/2+delta), all but at most
  18 delta Q phi(a)/a moduli in [Q, 2Q] coprime to a satisfy
  pi(x;q,a) = (1 + O_(a,delta,A)((log x)^(-A))) pi(x)/phi(q).
- [[maynard_2020_primes_arithmetic_progressions_large_moduli_i/corollary_1_4|Corollary 1.4]]
  (p. 4): the bound of Theorem 1.1 for q_1 <= x^(1/21) and
  q_2 <= x^(10/21-eps), moduli up to x^(11/21-eps).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Three leads turn on the multiplicative order of 2 modulo
primes:
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|the GRH-ARTIN row of L315's conditional-routes market]],
whose THIN-ARTIN bridge draws on a supply of primes p with
ord_p(2) = p - 1;
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568's dlog-avoidance lead]],
whose subgroup-interval counts are nontrivial only once the order of 2
modulo the conductor is a power of the conductor; and
[[../wiki/research/wall/wallk/anchored_census_transport_l273/leads/hasse_even_order_density/_index|L273's Hasse even-order density lead]],
which calibrates the parity of ord_p(2) over the primes. A level of
distribution beyond x^(1/2) for one fixed class is the kind of input that
unconditional work on primes with a prescribed primitive root (Gupta and
Murty, Heath-Brown; the library holds neither, and neither is checked here)
uses for the class 1, that is for the primes p with q dividing p - 1, and
Theorem 1.1 is a bound of that kind for every fixed class, so the paper is
context and a possible technique, not a consumed result. It gives no prime
with primitive root 2 and no lower bound on ord_p(2) at any prime; it says
nothing about the prime divisors of a prescribed conductor 2^E - 3^k, which
THIN-ARTIN asks for, or about discrete-log position. The market kills its
Artin row for L568's every-rung target by
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (vi)]]
whatever the supply, so such an input could matter there only for the
bounded-index route the market names, which owes its own three bridges; and
it adds nothing to the Hasse lead, whose density is already unconditional.

The [[../wiki/theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_index|uniform length theorem]]
uses (1.2). Each offset selects its own reduced class, so the
supremum over classes must lie inside the sum over moduli.
The moduli there are at most the cube root of the counting
variable. Theorem 1.1 is not needed for that application.
