---
name: alexeev_2026_short_proofs_combinatorics_probability_number_theory
title: "Alexeev–Putterman–Sawhney–Sellke–Valiant (2026): Short proofs in combinatorics, probability and number theory II"
desc: |
  Five short proofs, among them a randomized van der Corput sequence in R/Z
  whose partial exponential sums at frequency k are O(sqrt(k log 2k))
  uniformly in the length (Theorem 3.1), and the failure of a sparse
  Erdos-Turan bound for the arguments of polynomial zeros (Theorem 5.1).
  Exponential-sum and discrepancy context for L321's missing-floor door.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-11-25T12:50:45Z
---

# Alexeev–Putterman–Sawhney–Sellke–Valiant (2026): Short proofs in combinatorics, probability and number theory II

[[_index|..]]

[[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_2_1|theorem_2_1]]: Shows that for r at least 3, k at least 4 and n at least 72 some n-point
planar set with no k collinear points and no ordinary r-clique has at least
n^2/12 - (10/3)n ordinary lines.

[[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_3_1|theorem_3_1]]: Constructs a sequence in R/Z whose partial exponential sums at frequency k
are bounded uniformly in the length by a constant times sqrt(k log 2k), for
every k at least 1.

[[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_4_1|theorem_4_1]]: Gives for every m at least 1 an explicit K4-free graph on 20m+31 vertices
with chromatic number 4, every proper subgraph 3-colorable, and at most 10
chords in every cycle.

[[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_5_1|theorem_5_1]]: Shows that no absolute constant C bounds the angular discrepancy of the
zeros of every polynomial by C sqrt(nu(f) log M(f)), where nu(f) counts the
nonzero coefficients.

[[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_6_1|theorem_6_1]]: Proves that for each fixed integer a at least 1 only finitely many n have
n - ak^2 prime for every k at least 1 coprime to n with ak^2 < n.

***

Boris Alexeev, Moe Putterman, Mehtaab Sawhney, Mark Sellke, Gregory Valiant,
Short proofs in combinatorics, probability and number theory II.
arXiv:2604.06609 (2026). The copy read is version 1, dated April 9, 2026,
28 pp.

This sequel gives five short solutions to Erdos problems, the proofs again due
to an internal OpenAI model. Theorem 2.1 disproves the hope that the number of
ordinary lines under a forbidden-ordinary-clique constraint is o(n^2): for r >=
3, k >= 4 and n >= 72 it constructs n-point sets with no four collinear points
and triangle-free (indeed bipartite, Propositions 2.4 and 2.5) ordinary-line
graph having at least n^2/12 - (10/3)n ordinary lines, using a cyclic subgroup
Z/7mZ of the real points of the elliptic curve y^2 = x^3 - x + 1 with the zero
class mod 7 deleted (a few of its points added back when 6 does not divide n).
Theorem 3.1 exhibits a prefix-randomized binary van der Corput sequence with A_k
= sup_N |sum_{n<N} e^{2 pi i k x_n}| = O(sqrt(k log 2k)) for all k >= 1, which
the paper calls sharp up to the logarithm against Clunie's lower bound k^{1/2}
for the limsup over N, valid for infinitely many k; in particular the limsup is
o(k). Theorem 4.1 gives explicit K_4-free graphs G_m on 20m+31 vertices, a
caterpillar of pentagonal blocks plus one special vertex, having chromatic
number 4, every proper subgraph 2-degenerate hence 3-colorable, and every cycle
carrying at most ten chords. Theorem 5.1 constructs fewnomials with nu(f) = N+2,
coefficient parameter M(f) < 3 and a positive real root of multiplicity N+1, so
no sparse Erdos-Turan discrepancy bound of order sqrt(nu(f) log M(f)) can hold.
Finally Theorem 6.1 proves that for each fixed a >= 1 only finitely many n
satisfy that n - a k^2 is prime for all k >= 1 with (k,n)=1 and a k^2 < n; the
proof is a short deduction from Pollack's Theorem 1.3 on small prime quadratic
residues, restated as Theorem 6.3. Remark 6.2 states that the theorem is
ineffective because Pollack's argument uses Siegel's theorem, and notes
computation suggests the largest such n for a = 1 is 1722. That ineffectivity
is that of Pollack's proof as written: on the corpus's reading recorded on
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_3|the Pollack Theorem 1.3 page]],
Siegel's theorem is that proof's one ineffective input, so its threshold is
computable in principle (the corpus's reading, not independently reviewed).
The Theorem 6.1 page lists the other inputs of its proof.

Source: <https://arxiv.org/abs/2604.06609v1>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2604.06609), every other right
reserved.

**Result pages.**

- [[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_2_1|Theorem 2.1]] (p. 3): for r >= 3, k >= 4 and n >= 72,
  F_{r,k}(n) >= n^2/12 - (10/3)n, with Propositions 2.4 (p. 4) and 2.5
  (p. 6) on the bipartite ordinary-line graph of the elliptic-curve set.
- [[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_3_1|Theorem 3.1]] (p. 8): a sequence in R/Z with
  sup_{N >= 1} |S_N(k)| << sqrt(k log(2k)) for all k >= 1, with
  Proposition 3.5 (p. 10), the uniform dyadic block estimate.
- [[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_4_1|Theorem 4.1]] (p. 15): for every m >= 1 an explicit
  K_4-free graph on 20m+31 vertices with chromatic number 4, every proper
  subgraph 2-degenerate, and at most 10 chords in every cycle.
- [[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_5_1|Theorem 5.1]] (p. 22): no absolute constant C gives
  the discrepancy bound C sqrt(nu(f) log M(f)) for all polynomials and
  intervals, with Lemma 5.4 (p. 23) and Proposition 5.6 (p. 24).
- [[alexeev_2026_short_proofs_combinatorics_probability_number_theory/theorem_6_1|Theorem 6.1]] (p. 26): for each fixed a >= 1 only
  finitely many n have n - a k^2 prime for all k >= 1 coprime to n with
  a k^2 < n, with Remark 6.2 and Pollack's theorem as Theorem 6.3 (p. 26).

**Read status.** Claims checked: the statements on the result pages were read
clause by clause on the printed pages; the proofs were read for structure,
and the proof of Theorem 6.1 also for the inputs it uses.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. Theorem 3.1 is an
exponential-sum construction: a randomized binary van der Corput sequence in
R/Z whose partial sums at every frequency k stay below a constant times
sqrt(k log 2k), uniformly in the length, against Clunie's lower bound k^{1/2}
for infinitely many k. Through the Erdos-Turan inequality, Fourier bounds of
this kind give discrepancy upper bounds, the side that obligation 2 of
[[../wiki/research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor/_index|L321's missing-floor door]]
records as the wrong one for the floor it seeks, an anti-concentration
statement near 0. The sequence is built for the purpose and is not a
strip-residue set, an orbit of the map or a rotation by log_2 3, so the theorem
bounds nothing the corpus studies. Theorem 5.1 concerns the angular
distribution of polynomial zeros (the Erdos-Turan theorem on zeros), not the
discrepancy inequality. No claim or lead cites the source.
