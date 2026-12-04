---
name: research/g2_divergence/positive_density_constant/loss_ledger
desc: |
  Loss ledger for the explicit density constants of Lau, Shaik and
  Mazur. It traces each exponential level to the estimate or
  construction that costs it. Lau's D_A = 2^(2^(2^163)): two levels come
  from the seed search and the top number from the mixing and histogram
  constants. Shaik's c_* comes out near a six-fold tower (derived), and
  Mazur's is seven-fold.
tags: []
sources: []
created: 2026-11-03T17:45:00Z
updated: 2026-12-04T03:27:45Z
---

# research/g2_divergence/positive_density_constant/loss_ledger

[[research/g2_divergence/positive_density_constant/_index|..]]

***

This ledger supports
[[research/g2_divergence/positive_density_constant/_index|the attack on the
explicit constant]]. Page numbers are the printed pages of the held PDFs, read
from the page images, because the transcriptions flatten stacked exponents.
Values marked *computed* were evaluated here from the papers' own displayed
formulas, and lg is log_2. The corresponding library cards record the papers'
statements as checked against the print, with no proof verified here, so this
ledger reports what the proofs as printed would cost, not that they are correct.

## Lau: D_A = 2^(2^(2^163))

[[../library/lau_2026_explicit_positive_lower_density/_index|Lau's paper]]
assembles D_A in eight steps; the tower is read off at the end.

1. **Fourier bound.** Theorem 14.6 (p. 59) gives |μ̂_n(ξ)| ≤ (D_F/n)^A for
   every n ≥ 1 and every ξ prime to 3, where μ_n is the law of the offset
   residue mod 3^n. For propagation it uses the bootstrap set: A_b = 1.7 and
   D_F(b) ≈ 2^48.93. The far-gap threshold of Case 3 in Section 13 sets D_F,
   and the near-top Case 2 caps A_b below about 1.707 (computed).
2. **Mixing.** Proposition 4.1 (pp. 10, 13) bounds ⟨|ρ_d − ρ_m∘pr|⟩ by the
   profile M_b(m) ≈ 18 B_F(b) m^(−1.45)(c_b log m + d_b), valid for
   d ≥ m ≥ 2^80. Here B_F(b) = (7.5 D_F(b))^1.7 < 2^88.12, and the exponent
   1.45 = A_b − 1/4 loses 1/4 to the binomial head count of Lemma 4.7 (p. 12).
   The threshold 2^80 never binds: every level used is above 2^152.
3. **Histogram.** Proposition 16.5 (p. 65) states that for every positive odd t,
   the weighted sources of generation j fill no residue class mod 3^q
   (q ≤ 2δ_j) beyond the factor 344 j^(5/2) g^(j/2), with g = 101/100. That is
   2^112.3 at j0 (computed). The bound is pure packing with no averaging over
   t. Within one (length, degree) class the weights are equal, and the filter
   0 ≤ off(w) ≤ 3/4 + 2^−8 confines the sources to a short interval, so each
   class contributes below 97/128. The factor is the number of (length,
   degree) classes.
4. **Propagation.** Proposition 6.1 and Corollary 6.2 (p. 17) give
   |Z_{j+1}(t) − Z_j(t)| ≤ E_j for every t. Here E_j is the histogram factor
   times twice M_b(2^12 g^j), plus the block deficits, and E_j ≤
   0.007584·0.990945^(j−9853) + 2^−90·0.995^(j−9853). The first term behaves
   like 2^97.6 j^(5/2) δ_j^(−0.95) up to a logarithm (computed). Its exponent
   0.95 = A_b − 3/4: the histogram's g^(j/2) ≈ δ_j^(1/2) costs a further 1/2.
   The tail must stay below 6/7 (Lemma 6.3, p. 18), which fixes j0 = 9853.
   That is within four generations of the least admissible j for these
   constants (computed), and gives δ_j0 ≈ 2^155.46.
5. **Period.** Lemma 6.4 (p. 18): words of generation j0 have length near
   100 δ_j0. The 100 is 1/(g − 1), from the growth rate 1.01 that Section 8's
   clock needs. So Z_j0 has period 3^d0 with d0 = 5·2^160; the constraints
   (6.6)–(6.7) as printed allow 4.326·2^160 to 5.05·2^160; the proof of
   Lemma 6.4 needs only 4.31·2^160 (computed).
6. **Main term.** Proposition 6.7 (p. 19): the mean of Z_j0 over the residues
   t ≡ 6275 (mod 3^8) is at least 6561 m_8 ≈ 0.8731 (computed), above
   13/15 + 2^−28. The mean over all residues is only about 0.217, the selected
   mass. The paper bounds Z_j0 from below only on average: some residue y0 with
   Z_j0(y0) > 13/15 exists, but none is identified.
7. **Seed.** Lemma 7.2 and Proposition 7.3 (p. 23): the candidates
   (2^a t − 1)/3 meet every class mod 3^d0 once per 3^d0 consecutive values of
   (a − a_0)/2. Two windows are used, so that one of the two hits is not
   S-periodic. Hence a ≤ 66177 + 4·3^d0 and t1 < 2^(5·3^d0) t.
8. **Assembly.** Proposition 7.4 and display (7.2) (pp. 23–24): the count at
   the seed is above 2^−212 t1^(−25/11) X. This needs
   lg D_A ≥ 212 + (125/11)·3^d0, and reachability needs
   lg D_A ≥ 5 + 2^352 + 5·3^d0. The exponent 25/11 is 1 + 1/(2·1.8693) plus a
   small logarithmic absorption, from the census (6.13) (p. 22), plus 1 from
   counting sources through weights. The paper takes
   lg D_A = 2^(2^163) > 16·3^d0.

**Reading the tower.** 3^d0 = 2^(2^162.986) (computed).

- The innermost 2^163 is d0·lg 3, and d0 ≈ 465·k_j0 (Lemma 6.4 needs only about
  401·k_j0) is a polynomial in the mixing and histogram constants.
- The next level is the residue window 3^d0.
- The outer level is the seed size 2^a.

So the seed search supplies two of the three levels, and the analytics supply
the top number. In the scaling lg k_j0 ≈ [lg K + 2.5 lg j0 + lg log k +
O(1)]/(α − 1/2), where M_b(x) ≤ K x^(−α) log x (computed), the top number moves
in these steps:

- about 1.1 bits per bit of the mixing coefficient;
- about 9.7 bits for each 0.1 added to A_b;
- about 3.3 bits for faster scale growth;
- to about 114 for a histogram factor polynomial in j.

None of these changes the number of levels.

**Two further double towers.**

- **Reachability (Prop. 6.9, p. 20).** Every X ≥ 2^(2^352) t is reachable at a
  generation j ≥ J_c = 23000. The exponent 2^352 is near 5/12 of the word
  length at J_c. Once the seed levels go, this is the floor of the cutoff-free
  form. It drops to about 2^(2^208) if the terminal error of Proposition 6.11
  ran with the bootstrap Fourier set (J_c near 13100, computed). That its proof
  does not need the larger exponent is this ledger's own reading; the paper says
  (p. 9) that the original set's larger exponent serves the terminal error and
  the census.
- **The census factor t^(14/11) (6.13).** It enters the seed through
  t1^(−25/11) and adds no level.

**True size of the analytic inputs.** The Fourier bound is far from the truth
at every level that can be computed. The exploratory table on the
[[research/g2_divergence/positive_density_constant/seed_coverage|coverage
page]] gives max over primitive ξ of |μ̂_n(ξ)| about 3.7/n^2 for 10 ≤ n ≤ 15,
against the proved (2^48.93/n)^1.7. The one-level mixing mean
⟨|ρ_n − ρ_(n−1)∘pr|⟩ is about 1.8/n there. These values bear on how small d0
could become if the analysis were sharp. They leave the seed levels untouched.

## Shaik: c_* near a six-fold tower (derived)

[[../library/shaik_2026_positive_density_every_rate/_index|Shaik's paper]]
defines c_* = c_FM(W_*) by a recipe and evaluates neither c_* nor its cutoff
(I.constants, p. 3; D.densityrecipe, p. 53; p. 62). The chain below is derived
here from those recipes.

1. **Fourier coefficient.** Theorem E.1 (p. 93) proves
   |E e^(2πiξX_n/3^n)| ≤ (3M)^B n^(−B). The coefficient is triple-exponential:
   a quartic recurrence v_(i+1) = v_i + H(v_i + 1)^4 + K + 2 is iterated about
   2^174.65 times (E.recipe, p. 93), giving lg lg lg C_primitive ≈ 175.65; the paper
   prints < 176. The order 6409 is the least β above
   A + 2 + (A + 1)^2/(2 log 2) (E.budget, p. 98).
2. **Mixing coefficient.** C_6 = 2 C_primitive 20^6409 + 2 (Section 6), with
   mixing exponent 2314/25 (M.envelope, p. 29).
3. **Roots.** The roots are R_s = (4^s − 1)/3 for s in [H, H + 3^q) with
   3 ∤ s, H = 2^26 + 1 (R.pool, p. 40). They form a complete residue period mod
   3^q, so the root score W_* ≈ 4^(−3^q) pays the same full period as Lau's
   seed. The conductor q is polynomial in C_6 (derived), so lg(1/W_*) is
   already four levels high.
4. **Coarse level and density.** The coarse level grows like
   m ≈ (C_6/W_*)^(25/2314), and the moment ceilings convert marked mass into
   sources at an exponential rate in m: (57/50)^m for the 3/2-moment branch
   that attains c_* (F.ceilings, p. 47; D.capacity, pp. 49–50). Hence
   lg(1/c_*) is near 0.18 m, a sixth level (derived).

Proposition 11.4 (p. 61) compares the formula with Mazur's printed constant
only at Mazur's coarse level; it does not size c_*. By the same accounting,
Mazur's printed constant is about a seven-fold tower. Two different arguments
would each remove a level of Shaik's tower:

- polynomial bounds for the second and 3/2-moment ceilings, which the paper's
  own depth-16 tables suggest (it calls subexponential bounds open, p. 62);
- a root pool of size 3^O(q) covering every residue class mod 3^q, which is
  the coverage question of the attack.

## Mazur: a seven-fold tower

[[../library/lau_2026_explicit_positive_lower_density/appendix_b|Lau's
Appendix B]] bounds the density constant and cutoff of
[[../library/mazur_2026_positive_density_log_time/section_8|Mazur's Section 8
recipe]] by a tower of seven 2s topped by 173. The mechanism is visible in the
recipe. The seed bound M_bound = 4^(2b + 1 + 3^q) and the mixing coefficient C,
itself a tower, both enter the coarse level m = ⌊(88 M_bound C)^(1/6)⌋ + 1. The
density then pays 2^(−m) through the height bound ρ_m ≤ (2/3)2^m, which puts
the seed's period and the coefficient inside a further exponential. Lau
replaces the height bound by a census with clipping (Prop. 6.12, Lemma 6.13,
pp. 21–22), paying t^(14/11) instead of 2^(−m), and his explicit Fourier
constants keep the mixing coefficient near 2^96 for the bootstrap set (4.5), and
at 2^365 for the original set, which the census (6.12) and the terminal error
use. Those are the changes that bring seven levels down to three.
