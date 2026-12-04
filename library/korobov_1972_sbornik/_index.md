---
name: korobov_1972_sbornik
title: "Korobov (1972): distribution of digits in periodic fractions"
desc: |
  Korobov (1972): the count of a digit block in the first P positions of
  the base-q period of a/m equals the count of x < P with a q^x in a
  residue window modulo m (identity (4)); for m = p^α,
  |Σ_{x<P} e^{2πi a q^x/p^α}| < 3P^{1−γ/r²} with γ = 1/(3·10⁶), P^r = p^α,
  α > 12β and 1.5 < r < α/(8β) (Theorem 4), and for α > 16β and
  2 < r < α/(8β), N_P = P/q^n + O(r P^{1−γ/r²} ln P) (Theorem 5). Russian
  original (Mat. Sb.) and English translation (Math. USSR-Sb.) read, each
  statement located in both.
tags: []
sources: []
license:
  korobov_1972_sbornik_english.pdf: reserved
  korobov_1972_sbornik_russian.pdf: reserved
created: 2026-09-09T20:39:32Z
updated: 2026-12-04T02:09:50Z
---

# Korobov (1972): distribution of digits in periodic fractions

[[_index|..]]

[[korobov_1972_sbornik/identity_4|identity_4]]: N_P(δ_1 ⋯ δ_n; a/m) = T_P(h_1, h_2): the number of x < P at which the
block δ_1 ⋯ δ_n starts in the base-q period of a/m equals the number of
x < P with a q^x ≡ y (mod m), h_1 < y ≤ h_2, for h_1 = [tm/q^n],
h_2 = [(t+1)m/q^n], 0.δ_1 ⋯ δ_n = t/q^n (Mat. Sb. 89(131) (1972), pages
655 and 658; translation pages 660 and 664).

[[korobov_1972_sbornik/theorem_4|theorem_4]]: For p prime, m = p^α, (q, p) = (a, p) = 1, α > 12β, γ = 1/(3·10⁶) and r
defined by P^r = p^α: if 1.5 < r < α/(8β) then
|Σ_{x=0}^{P−1} e^{2πi a q^x/p^α}| < 3P^{1−γ/r²} (Mat. Sb. 89(131) (1972),
page 666; translation pages 671–672); β is defined by (7). The remarks after
the proof place the threshold of nontriviality at P of order
e^{M ln^{2/3} τ}, M ≤ 165.

[[korobov_1972_sbornik/theorem_5|theorem_5]]: For p prime, (a, p) = (q, p) = 1, α > 16β, γ = 1/(3·10⁶) and P^r = p^α:
if 2 < r < α/(8β) then for every n ≥ 1 and every n-digit block,
N_P(δ_1 ⋯ δ_n; a/p^α) = P/q^n + O(r P^{1−γ/r²} ln P) (Mat. Sb. 89(131)
(1972), page 669; translation page 675).

***

## Source and access

N. M. Korobov (Н. М. Коробов), *О распределении знаков в периодических
дробях*, Matematicheskii Sbornik (Novaya Seriya) **89(131)** (1972),
no. 4(12), 654–670, UDC 511.13 (Math-Net.Ru record
[sm3253](https://www.mathnet.ru/eng/sm3253)); English translation *On the
distribution of digits in periodic fractions*, Mathematics of the
USSR-Sbornik **18** (1972), no. 4, 659–676, DOI
[10.1070/SM1972v018n04ABEH001870](https://doi.org/10.1070/SM1972v018n04ABEH001870)
(Crossref). The Russian first page prints "1972 МАТЕМАТИЧЕСКИЙ СБОРНИК
Т. 89(131), № 4(12)" and "УДК 511.13"; the translation's first page prints
"Mat. Sbornik Tom 89 (131) (1972), No. 4 / Math. USSR Sbornik Vol. 18
(1972), No. 4", "AMS (MOS) subject classifications (1970). Primary 10A30"
and the notice "Copyright © 1974, American Mathematical Society", quoted
as printed and with nothing inferred from it. (The translation renders
"знаков" as "digits"; the Russian word means "signs" or "symbols".) Both
copies are the Math-Net.Ru full texts:

- Russian original
  (`https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=3253&what=fullt&option_lang=eng`),
  17 page images (printed 654–670; PDF page n is printed page n + 653) with
  an OCR layer that garbles the mathematics. The copy read was
  `korobov_1972_sbornik_russian.pdf`
  (1,170,854 bytes). Math-Net.Ru's terms page states that its materials are "fully
  copyrighted" and that reproduction requires written permission, naming no
  license (https://www.mathnet.ru/php/agreement.phtml?option_lang=eng, read
  2026-10-02).
- English translation
  (`https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=3253&what=fullteng&option_lang=eng`),
  18 page images (printed 659–676; PDF page n is printed page n + 658), OCR
  layer likewise unreliable. The copy read was
  `korobov_1972_sbornik_english.pdf`
  (707,258 bytes).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

Every statement below was read on the page images and is located as
"Russian page / English page". Neither copy carries a printed usage notice
beyond the AMS copyright line quoted above. Korobov's 1992 book
*Exponential Sums and their Applications*, which the consumers cite beside
this paper ("Thm 32"; "book 1992"), is a distinct work not held.

## Digest and reading status

Setting (654–655 / 659–660). a/m is an irreducible proper fraction and
q ≥ 2 an integer coprime to m; the base-q expansion a/m = 0.γ_1 γ_2 ⋯ is
purely periodic, γ_{x+τ} = γ_x for x ≥ 1 (1), with period τ the exponent
to which q belongs modulo m. For P ≤ τ, n ≥ 1 and a fixed n-digit base-q
block δ_1 ⋯ δ_n, N_P(δ_1 ⋯ δ_n; a/m) is the number of x ∈ {0, …, P − 1}
with γ_{x+1} ⋯ γ_{x+n} = δ_1 ⋯ δ_n (2) — the number of appearances of the
block among the first P groups of n adjacent digits — and R_n is its
deviation from the mean, N_P = P/q^n + R_n; Korobov's earlier paper [1]
treated n = 1 and P = τ. T_P(h_1, h_2) is the number of solutions of

    a q^x ≡ y (mod m),   0 ≤ x < P,   h_1 < y ≤ h_2,                   (3)

and [[korobov_1972_sbornik/identity_4|identity (4)]],
N_P(δ_1 ⋯ δ_n; a/m) = T_P(h_1, h_2) "for a special choice of integers h_1
and h_2", reduces digit distribution to counting solutions of (3) and
hence to the trigonometric sums S(P) = Σ_{x=0}^{P−1} e^{2πi a q^x/m},
P ≤ τ (5); the choice is made in the proof of Theorem 1 (657–658 /
662–664), where 0.δ_1 ⋯ δ_n = t/q^n, h_1 = [tm/q^n], h_2 = [(t + 1)m/q^n]
and the identity is display (14). Section 1 (656–662 / 661–667): for
m = p_1^{α_1} ⋯ p_s^{α_s} (printed p_1^{α_1} ⋯ p_1^{α_s} on English p. 661,
a misprint), m_0 = p_1 ⋯ p_s (printed p_1^{α_1} ⋯ p_s^{α_s} on the same
English page, a misprint for the Russian p_1 ⋯ p_s) and τ_0 the exponent of q
modulo m_0, the exponents β_1, …, β_s are defined by
q^{(μ+1)τ_0} − 1 = u_0 p_1^{β_1} ⋯ p_s^{β_s}, (u_0, p_1 ⋯ p_s) = 1 (7),
with μ = 1 if m ≡ 0 (2), τ_0 ≡ 1 (2) and q ≡ 3 (4), and μ = 0 otherwise;
m′ = p_1^{β_1} ⋯ p_r^{β_r} p_{r+1}^{α_{r+1}} ⋯ p_s^{α_s} (8) keeps the
primes with α_ν > β_ν in the first r places; τ′ is the exponent of q
modulo m′, and τ = (m/m′) τ′ with τ′ = 2τ_0 or τ_0 according to (9).
Properties 1° and 2° (656–657 / 661–662) express T_τ(h_1, h_2) through
T_{τ′}: 1° at (h_1, h_1 + h′) for any h′ ≥ 0 with h_2 ≡ h_1 + h′ (mod m′)
(Theorem 1's proof takes the least such h′), 2° at any (h_1′, h_2′) with
h_1′ ≡ h_1, h_2′ ≡ h_2 (mod m′) and h_2′ ≥ h_1′ — the alignment
bookkeeping between windows and the shorter period. Theorem 1
(657 / 662): N_τ(δ_1 ⋯ δ_n; a/m) = τ/q^n + R_n with |R_n| ≤ (1 − 1/q^n) τ′
(11), an estimate the introduction calls not further improvable; Theorem
2 (659 / 664–665) relates the block counts of two fractions with the same
prime divisors through equality (6). Section 2 (662–670 / 667–676): Lemma
2 (662 / 667): for an integer m ≥ 2, m′ as in (8), (b, m) = d, (q, m) = 1
and τ the exponent of q modulo m, if P ≤ τ and d < m/m′ then
|Σ_{x=0}^{P−1} e^{2πi b q^x/m}| < √(m/d) (1 + ln(m/d)) (19). Its proof
(662–663 / 667–668) bounds the complete sum
σ(a) = Σ_{x=0}^{τ−1} e^{2πi(a q^x/m + cx/τ)}, (a, m) = 1, by √m, comparing
τ|σ(a)|², the sum of |σ|² over the τ numerators a q^y, with the sum over all m
residues, and reaches P < τ by the usual completion (20), which gives
√m (1 + ln m) when (b, m) = 1 without using d < m/m′. When every α_ν ≤ β_ν,
in particular for every squarefree m, primes included (each β_ν ≥ 1 by (7)),
m′ = m and no d satisfies d < m/m′. Theorem 3 (663–664 / 668–669): if every
α_ν ≥ 2 and P ≤ τ, then for every n ≥ 1, every n-digit block and every
ε > 0, N_P(δ_1 ⋯ δ_n; a/m) = P/q^n + O(m^{1/2+ε}), the constant depending
only on ε. Its proof (664–665 / 669–670) writes N_P = T_P(h_1, h_2) by (14)
and (22), expands it by finite Fourier inversion (23), splits the frequencies
z by d = (z, m) (24), applies (19) when d < m/m′ and the trivial bound
otherwise, and uses α_ν ≥ 2 for τ m′/m = τ′ < p_1 ⋯ p_s ≤ √m. The
introduction (655 / 660–661) states the formula without the hypothesis
α_ν ≥ 2 and concludes that blocks are uniformly distributed in the part
m^{1/2+ε} < P < τ of the period. Lemma 3
(665–666 / 671), a bound for the double sum (26) through the number
N_{k,n}(P) of solutions of Vinogradov's system; and then, for p prime, m = p^α and β, τ, τ′ as in (7) and (9),
[[korobov_1972_sbornik/theorem_4|Theorem 4]] (666 / 671–672): if
(q, p) = 1, (a, p) = 1, α > 12β, γ = 1/(3·10⁶) and r is defined by
P^r = p^α, then for 1.5 < r < α/(8β),
|Σ_{x=0}^{P−1} e^{2πi a q^x/p^α}| < 3P^{1−γ/r²}. The remarks after its
proof (669 / 674–675) state without detail that for sufficiently large α
the estimate, complemented by Lemma 2, is nontrivial for all P beyond a
very small part of the period; that for any fixed ε ∈ (0, 1) there are
constants γ_1 > 0 and α_0 = α_0(β, ε) with |Σ| < 3P^{1−γ_1 ε²} for α > α_0
and every P > τ^ε; and that the smallest P for which Theorem 4 can be
nontrivial are of order e^{M ln^{2/3} τ} with M ≤ 165 an absolute
constant (the introduction, 656 / 661, writes the threshold as
P > e^{165 ln^{2/3} τ}).
[[korobov_1972_sbornik/theorem_5|Theorem 5]] (669 / 675): if
(a, p) = 1, (q, p) = 1, α > 16β, γ = 1/(3·10⁶), P^r = p^α and
2 < r < α/(8β), then for every n ≥ 1 and every n-digit block,
N_P(δ_1 ⋯ δ_n; a/p^α) = P/q^n + O(r P^{1−γ/r²} ln P). The bibliography
has three items.

The corpus consumes the paper on research pages only; two claim cards credit
it without consuming it, and it carries no standing here.
[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] credits identity (4), Lemma 2 and Theorem 3 as the source of its
dyadic-window reading of the digits, its complete-sum bound and its composite
Fourier inversion, and says which moduli the printed hypotheses α_ν ≥ 2 and
d < m/m′ leave out and that its bound follows there from the proof of
Lemma 2 by a routine step;
[[../wiki/theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_index|L1225's
card]] credits identity (4) for its full-order window count.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's
korobov_repetend_reformulation route]] is built on identity (4), read
backward at q = 2 and odd conductors D as "the windowed ⟨2⟩-coset minimum
… is the first-occurrence position of the corresponding bit-block in the
binary repetend of a/D"; it records Theorem 4's bound and Theorem 5's
block-count form, the e^{M ln^{2/3} τ} threshold with M ≤ 165 and the
P > τ^ε remark as the "ceiling" of its two-sided frontier, and names
Korobov's h′-terms as its alignment obligation. Its "edition caveat" that
γ appears as 1/(2·10⁶) in one edition is not borne out by the two 1972 editions
read: both print γ = 1/(3·10⁶) in Theorems 4 and 5 and the exponent 1 − 1/(3·10⁶
r²) at the end of Theorem 4's proof (669 / 674). The route states Theorem 4's
hypotheses α > 12β, 1.5 < r < α/(8β) and the coprimality conditions beside its
ceiling.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|L527's deficit_correlation_closure route]] reads the theorem as effective
power-saving cancellation for {a · 2^j mod 3^k} in ranges
N ≥ exp(c (k log 3)^{2/3}), a derived reading consistent with Theorem 4 at
p = 3, q = 2 (where (7) gives β = 1), not a printed statement.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's
prime_power_conductor_frontier lead]] and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/_index|its
leads index]] assign the p = 3, k → ∞, full-index ⟨2⟩ regime to
Korobov (this paper and the 1992 book) on the authority of Shparlinski's
2016 survey and price the bounds as equidistribution;
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|coset_minimum_duality]]
files the paper in the "Stoneham/Korobov normality line" and the
"Korobov/Konyagin–Shparlinski class";
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/center_gate_descent_transfer/_index|center_gate_descent_transfer]]
names "the Korobov equidistribution ceiling"; and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|L528's
routes index]] carries the route's row. The consumers set Korobov's
ceiling against the two-logarithm floor of
[[bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent (1996)]]
and its sharpening by
[[chim_2025_jnt/_index|Chim (2025)]]. On the shelves the card
sits on [[number_theory_exponential_sums|the exponential-sums
shelf]] beside
[[bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain–Konyagin–Shparlinski (2012)]].

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

The misprints of English page 661 are recorded with the setting above.

- Russian page 663, twice: the print has `θ^{2πi(a q^y q^x/m + cx/τ)}` and
  `θ^{2πi(y q^x/m + cx/τ)}`. The intended base of both exponentials is e.
- English page 667: the print has `θ^{2πi(a q^x/m + cx/τ)}` in the sum
  over x. English page 668: the print has `θ^{2πi(y q^x/m + cx/τ)}` in the
  sum over x. The intended base is e in both.
- Russian page 664, twice, in (24): the print has `θ^{−2πi yz/m}` and
  `θ^{2πi a z q^x/m}`. The intended base is e.
- Russian page 665 and English page 670: the print has `√m (Γ + ln m)^2`.
  The intended reading is `√m (1 + ln m)^2`.
- Russian page 666, in the product W: the print has `P/√q_ν`. The intended
  reading is `P^ν/√q_ν`.
- Russian page 667 and English page 672: the print has `n ≥ α/ − 1` with an
  empty denominator. The intended reading is `n ≥ α/s − 1`.
- English page 675: the print has `1:5 < r_ν`. The intended reading is
  `1.5 < r_ν`.

**Read status: claims checked.** Identity (4) with its window choice
(14), the definitions (1)–(3) and (5), displays (7)–(9), properties 1° and
2°, Theorem 1's statement, Lemma 2, Theorem 3, Theorem 4 with the remarks
following its proof, and Theorem 5 were read clause by clause on the page
images of Russian pages 654–658, 662–664, 666 and 669 and English pages
659–664, 667–669, 671–672 and 674–675. The proofs of Lemma 2 and Theorem 3
(Russian 662–665, English 667–670) were read for their steps and the
hypotheses each step uses. Theorem 2 and Lemma 3 were read only in the
introduction's summaries and by their headings; the other proofs (Russian
657–659 and 665–670, English 662–664 and 670–676) were not read beyond the
lines that fix the window choice and the final display of Theorem 4's proof,
and nothing here verifies a proof.

## Extracted results

- [[korobov_1972_sbornik/identity_4|Identity (4): block counts as window counts of the walk a q^x mod m]].
- [[korobov_1972_sbornik/theorem_4|Theorem 4: the exponential-sum bound 3P^{1−γ/r²} at prime-power moduli]].
- [[korobov_1972_sbornik/theorem_5|Theorem 5: block counts in a part P of the period of a/p^α]].
