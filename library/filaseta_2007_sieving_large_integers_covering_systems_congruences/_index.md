---
name: filaseta_2007_sieving_large_integers_covering_systems_congruences
title: "Filaseta–Ford–Konyagin–Pomerance–Yu (2007): Sieving by large integers and covering systems of congruences"
desc: |
  Lower bounds for the density a finite system of residue classes with large
  moduli leaves uncovered, proving the Erdős-Selfridge and Erdős-Graham
  conjectures, and exact coverings by large squarefree moduli of moderate
  multiplicity. Structure theory for the residue-class partitions of Z that
  the Kourovka 21.74 question about CT(Z) concerns.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T14:17:40Z
---

# Filaseta–Ford–Konyagin–Pomerance–Yu (2007): Sieving by large integers and covering systems of congruences

[[_index|..]]

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/lemma_2_1|lemma_2_1]]: For every finite residue system, the uncovered density is at least the
product of (1 - 1/n) over the moduli minus the sum of 1/(n_i n_j) over
pairs of moduli that are not coprime.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/lemma_3_4|lemma_3_4]]: For moduli in (N, KN] of multiplicity at most s, the uncovered density is
at least alpha(C) raised to (1 + 1/Q)/delta(C') plus an error
O(s^2 log^2(QK)/Q), where C' is the Q-smooth part of the system.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_1|theorem_1]]: Infinitely many H with sigma(H)/H = (log log H)^(1/2) + O(log log log H)
have the property that every residue system on the divisors d > 1 of H
leaves density at least (1 + o(1)) times the product of (1 - 1/d).

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_2|theorem_2]]: A residue system with moduli above N, each of multiplicity at most
s <= exp(b sqrt(log N log log N)), and reciprocal sum at most c log L(N,s)
leaves a positive density uncovered, for 0 < b < 1/2 and
0 < c < (1 - 4b^2)/3.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_3|theorem_3]]: Moduli from (N, KN] of multiplicity at most s, with
K = L(N,s)^(((1 - log 2)^(-1) - epsilon)/s), leave a positive density
uncovered.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_4|theorem_4]]: Moduli from (N, KN] of multiplicity at most s, with
K = L(N,s)^((1/2 - epsilon)/s), leave uncovered density at least
(1 + O((log N)^(-lambda))) alpha(C); the generalization of Theorem B.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_5|theorem_5]]: For large N there is an exact covering system with squarefree moduli
greater than N in which no modulus occurs more than
exp(sqrt(log N log log N)) times.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_6|theorem_6]]: For integers N >= 1 and K sufficiently large, some choice of residues for
the distinct moduli in (N, KN] leaves density at most
K^(-1) exp(-log K / (3N)) uncovered.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_7|theorem_7]]: For a set of distinct moduli with least element N >= 3, the mean square of
delta(C) - alpha over all residue choices is O(alpha^2 log N / N^2).

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_a|theorem_a]]: For 0 < c < 1/3 and N large, any finite set of integers above N with
reciprocal sum at most c log N log log log N / log log N leaves a positive
density uncovered whatever residue classes are chosen.

[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_b|theorem_b]]: For distinct moduli in (N, KN] with K at most exp(c log N log log log N /
log log N), 0 < c < 1/2, the least uncovered density is (1 + o(1)) times
the product of (1 - 1/n).

***

Michael Filaseta, Kevin Ford, Sergei Konyagin, Carl Pomerance, Gang Yu, Sieving
by large integers and covering systems of congruences. Journal of the American
Mathematical Society 20 (2007), 495-517. arXiv:math/0507374,
doi:10.1090/S0894-0347-06-00549-2.

The paper proves strong forms of three conjectures about covering systems whose
moduli all exceed N. Theorem A shows that if 0 < c < 1/3, N is large in terms
of c, and S is a finite set of integers n > N with
Σ 1/n ≤ c log N log log log N / log log N, then the complement of any union of
residue classes r(n) mod n has positive density, which confirms the
Erdős-Selfridge conjecture that the reciprocal sum in a covering system with
distinct large moduli must be unbounded. Theorem 2 extends this to residue
systems whose moduli n > N have multiplicity at most
s ≤ exp(b√(log N log log N)) and reciprocal sum at most c log L(N,s), with
0 < b < 1/2, 0 < c < (1-4b²)/3 and N large in terms of b and c, yielding
positive uncovered density δ(C) > 0. Theorem B, for distinct
moduli in (N,KN] with 1 < K ≤ exp(c log N log log log N / log log N),
0 < c < 1/2 and N ≥ 20, gives δ⁻(S) = (1+o(1))α(S) as N → ∞, and with it the
Erdős-Graham conjecture that for fixed K > 1 the complement of any union of
classes with distinct moduli in (N,KN] has density at least d_K > 0, hence no
covering system with distinct moduli confined to (N,KN]. The key tool is
Lemma 2.1, δ(C) ≥ α(C) - β(C), together with sieve-style estimates (Lemmas
3.1-3.4, 4.1-4.2); Theorem 1 sharpens Haight's result by producing
non-covering H with σ(H)/H = (log log H)^(1/2) + O(log log log H). Theorems 3
and 4 carry the window results over to moduli with multiplicity; Theorem 5
constructs exact covering systems with squarefree moduli above N, each
modulus repeated at most exp(√(log N log log N)) times; Theorem 6 shows that
with distinct moduli in (N,KN] the uncovered density can fall well below 1/K
once K is large compared with N; and Theorem 7 shows that for distinct moduli
δ(C) is close to α(C) for most choices of residues. All of these are
statements about densities over Z: none of them locates an uncovered integer
in a finite interval.

## Finite estimates

The exact finite estimates and their hypotheses are as follows.

- Section 1, equation (1.1), gives a greedy construction of residues with
  $\delta(C)\leq\alpha(C)=\prod_{n\in S(C)}(1-1/n)$. Section 2, Lemma 2.1
  (equation (1.2), with the ordered refinement in Remark 1), gives for every
  finite residue system
  $$
  \delta(C)\geq\alpha(C)-\beta(C),\qquad
  \beta(C)=\sum_{i<j,\ (n_i,n_j)>1}\frac1{n_i n_j}.
  $$
  Neither assertion needs large moduli, distinct moduli, or a reciprocal-sum
  hypothesis.
- Section 3, Lemma 3.1, factors each modulus into its $Q$-smooth and
  $Q$-rough parts and proves the exact fibre average
  $\delta(C)=M^{-1}\sum_{h\bmod M}\delta(C_h)$. Lemma 3.2 assumes all moduli
  lie in $(N,KN]$ with multiplicity at most $s$ and bounds the average rough
  collision term by $O(s^2\log^2(QK)/Q)$. Lemma 3.3 lower-bounds the average
  $\alpha(C_h)$ provided the $Q$-smooth subsystem $C'$ has
  $\delta(C')>0$. Lemma 3.4 combines them into
  $$
  \delta(C)\geq
  \alpha(C)^{(1+1/Q)/\delta(C')}
  +O\!\left(\frac{s^2\log^2(QK)}Q\right),
  $$
  uniformly in the displayed parameters. The $O$-term has unspecified sign,
  so positivity requires the main term to dominate its magnitude.
- Section 4, Theorem 2, applies to moduli $n>N$ of multiplicity at most
  $s\leq\exp(b\sqrt{\log N\log\log N})$, where $0<b<1/2$, and assumes
  $\sum 1/n\leq c\log L(N,s)$, where
  $L(N,s)=\exp\bigl(\log N\,\log\log(s\log N)/\log(s\log N)\bigr)$, with
  $0<c<(1-4b^2)/3$; for $N$ sufficiently large in terms of $b$ and $c$ it
  concludes $\delta(C)>0$. Its $s=1$ specialization is Theorem A. For a
  one-residue, distinct-modulus system in $(N,KN]$, Theorem B gives
  $\delta^-(S)=(1+o(1))\alpha(S)$ when $N\geq20$ and
  $1<K\leq\exp(c\log N\log\log\log N/\log\log N)$ for fixed $c$ with
  $0<c<1/2$, the $o(1)$ depending only on $c$.
  The quantified version is Section 4, Theorem 4: for $0<\varepsilon<1/2$,
  $0<b<\frac12\sqrt\varepsilon$, $N\geq100$, moduli in $(N,KN]$ of
  multiplicity at most $s\leq\exp(b\sqrt{\log N\log\log N})$ and
  $K=L(N,s)^{(1/2-\varepsilon)/s}$, it gives
  $\delta(C)\geq(1+O((\log N)^{-\lambda}))\alpha(C)$ with $\lambda>0$
  depending only on $\varepsilon$ and $b$.
- Section 5, Theorem 6, is the adverse one-residue construction: for integers
  $N\geq1$ and sufficiently large $K$, residues can be chosen for every
  distinct modulus $N<n\leq KN$ so that
  $$
  \delta(C)\leq K^{-1}\exp\!\left(-\frac{\log K}{3N}\right).
  $$
  Lemma 5.1, used in that construction, says that random independent residues
  have mean residual density exactly $\alpha(C)$. Section 6, Theorem 7, gives
  the complementary normal-value estimate
  $\mathbb E|\delta(C)-\alpha(C)|^2\ll
  \alpha(C)^2\log N/N^2$ for a finite set of distinct moduli with minimum
  $N\geq3$.
- Section 5, Theorem 5, constructs exact coverings by squarefree moduli above
  $N$ with multiplicity at most
  $\exp(\sqrt{\log N\log\log N})$. It marks the scale at which Theorem 2's
  bounded-multiplicity protection can fail.

All systems in this paper are finite and the conclusions concern their
ordinary periodic density. Theorem 6 shows that even finite $\alpha$-comparison
deteriorates once the modulus window is allowed to become large.

Source: <https://arxiv.org/abs/math/0507374v3>.

The copy read for this card is the arXiv preprint, version 3
(arXiv:math/0507374v3, 9 August 2006, 28 pages); the labels and section
numbers above are that version's. The arXiv record carries no license field,
so arXiv's assumed license applies, every other right reserved.

**Read status: claims checked.** The hypotheses and statements
listed above were checked on the page images of the version 3 PDF. No proof
verification is recorded.

**Result pages.** Each states the result with its hypotheses as printed,
gives a proof outline and records its read depth (claims checked; no proof
checked). Labels and pages are those of the arXiv version 3 named above.

- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_a|Theorem A]] (p. 5): reciprocal sum at most
  $c\log N\log\log\log N/\log\log N$, $0<c<1/3$, with all moduli above
  $N$ and $N$ large in terms of $c$ forces $\delta^-(S)>0$; proves the
  Erdős–Selfridge conjecture.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_b|Theorem B]] (p. 5): $\delta^-(S)=(1+o(1))\alpha(S)$ for
  $S\subseteq(N,KN]$ in the stated range of $K$; proves the Erdős–Graham
  density conjecture.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/lemma_2_1|Lemma 2.1]] (p. 6): $\delta(C)\geq\alpha(C)-\beta(C)$ for
  every residue system, with Remark 1's sharper form.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_1|Theorem 1]] (p. 8): infinitely many non-covering $H$ with
  $\sigma(H)/H=(\log\log H)^{1/2}+O(\log\log\log H)$.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/lemma_3_4|Lemma 3.4]] (p. 14): the smooth-rough lower bound, with
  Lemmas 3.1–3.3 in its outline.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_2|Theorem 2]] (p. 15): positive uncovered density for moduli
  above $N$ of multiplicity at most $\exp(b\sqrt{\log N\log\log N})$ under
  (4.1).
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_3|Theorem 3]] (p. 17): positive uncovered density in windows
  with $K=L(N,s)^{((1-\log2)^{-1}-\varepsilon)/s}$.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_4|Theorem 4]] (p. 19): the quantified generalization of
  Theorem B.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_5|Theorem 5]] (p. 20): exact coverings by squarefree moduli
  above $N$ of multiplicity at most $\exp(\sqrt{\log N\log\log N})$.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_6|Theorem 6]] (p. 22): for integers $N\ge1$ and $K$ sufficiently
  large, residues for distinct moduli from $(N,KN]$ leaving at most
  $K^{-1}\exp(-\log K/(3N))$, with Lemma 5.1.
- [[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_7|Theorem 7]] (p. 25): the mean square of
  $\delta(C)-\alpha$ over residue choices is $\ll\alpha^2\log N/N^2$, for
  distinct moduli with least element $N\ge3$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Question (a) of
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74]]
asks whether a given element of CT(Z), the group generated by the class
transpositions of residue classes, permutes a nontrivial partition of
$\mathbb Z$ into residue classes. A partition of $\mathbb Z$ into finitely many
residue classes is an exact covering system, and this paper is structure theory
for such systems:
[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_5|Theorem 5]]
builds exact coverings whose moduli are squarefree and all exceed $N$, each
repeated at most $\exp(\sqrt{\log N\log\log N})$ times, close to the
multiplicity $\exp(b\sqrt{\log N\log\log N})$, $b<1/2$, up to which
[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_2|Theorem 2]]
rules out coverings with all moduli above $N$ under its reciprocal-sum condition
(4.1), and
[[filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_b|Theorem B]]
leaves positive density uncovered by distinct moduli confined to a short window
$(N,KN]$. It is context for the partitions that question concerns, not a
consumed result: the paper studies coverings of $\mathbb Z$ and their densities,
not class transpositions, permutations or decidability, and its systems are
finite, while
[[kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|the notebook's page for the problem]]
records that the print does not say the partition in (a) is finite.
