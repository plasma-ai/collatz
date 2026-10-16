---
name: erdos_1976_problem_graham
title: "Erdős–Szemerédi (1976): On a problem of Graham"
desc: |
  Proves Graham's conjecture for all sufficiently large primes: if every
  nonempty zero subset sum of p nonzero residues has the same number of
  terms, only two distinct residues occur. Its Theorem 1, every residue mod
  p a nonempty subset sum of a large, spread set of residues, is context
  for mod-p reachability in the cycle equation.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T15:28:38Z
---

# Erdős–Szemerédi (1976): On a problem of Graham

[[_index|..]]

[[erdos_1976_problem_graham/main_theorem|main_theorem]]: For every sufficiently large prime p, p nonzero residues modulo p whose
nonempty zero subset sums all have the same number of terms take at most
two distinct values.

[[erdos_1976_problem_graham/theorem_1|theorem_1]]: The Erdős–Szemerédi theorem behind Graham's conjecture for sufficiently
large primes.

***

Erdős, P. and Szemerédi, E., On a problem of Graham. Publ. Math.
Debrecen 23 (1976), no. 1--2, 123--127.

Graham conjectured that if a_1,...,a_p are non-zero residues mod p such that
every nonempty subset sum congruent to 0 mod p has a uniquely determined
number of terms, then only two distinct residues occur among the a_i. Erdős
and Szemerédi prove this for all sufficiently large primes p, noting that
extending the argument to small p would need heavy computation but no new
ideas, and that their proof is surprisingly complicated. The sharper
Theorem 1 states that if eta_0 is small enough, eta < eta_0, p > p_0(eta),
A = {a_1,...,a_l} is a set of non-zero residues with l > eta^{1/10} p and
every residue class t is taken by fewer than eta p of the a_i, then every
target r mod p is representable as a subset sum sum e_i a_i with e_i in
{0,1} not all zero. Graham's conjecture follows when each residue occurs
with multiplicity below eta_0 p, by splitting the multiset into two sets
each satisfying Theorem 1 so that the number of terms in a zero sum cannot
be unique. The proof works with the sets F(D) of subset sums of a subset D
and iterated sumsets X + Y through a Lemma on subsets B of A.

The copy read for this card is a five-page scan (Publ. Math. Debrecen 23
(1976), no. 1--2, 123--127, DOI 10.5486/pmd.1976.23.1-2.20; the byline prints
"E. Erdős"); printed p. n is PDF p. n - 122, and the text layer is noisy.
The paper's statement of Graham's conjecture has p non-zero residues; the
later Gao--Hamidoune--Wang theorem admits the residue 0. Read status: claims
checked for the conjecture as stated, Theorem 1, the deduction paragraph and
the statement of the Lemma (p. 123), read on the page image; the proof
(pp. 123--127) has not been checked. Result pages:
[[erdos_1976_problem_graham/main_theorem|main_theorem]]
and [[erdos_1976_problem_graham/theorem_1|theorem_1]]. No
copyright or license line is printed on the scan's pages; this article's own
record on the journal's site was not read, and the site's record for another
article (https://publi.math.unideb.hu/paper/2953, read 2026-10-02) shows only
the site-wide footer "© 2026, Publicationes Mathematicae, Debrecen, Hungary" and
names no license, every other right reserved.

Source: <https://users.renyi.hu/~p_erdos/Erdos.html>.

**Results.**

- Main theorem (p. 123, unnumbered): Graham's conjecture holds for all
  sufficiently large primes p: if all nonempty zero 0-1 combinations of p
  nonzero residues have the same number of terms, at most two distinct
  residues occur (result page
  [[erdos_1976_problem_graham/main_theorem|main_theorem]]).
- Theorem 1 (p. 123): If eta < eta_0 is small, p > p_0(eta), every residue
  occurs among the non-zero residues a_1,...,a_l fewer than eta p times and
  l > eta^{1/10} p, then every residue r mod p is a nonempty 0-1 subset sum of
  the a_i (result page
  [[erdos_1976_problem_graham/theorem_1|theorem_1]]).
- Lemma (p. 123): with delta = eta^{1/10}, every subset B of A with
  |B| > |A|/2 contains a D whose set F(D) of 0-1 subset sums has more than
  |D|/(2 delta^2) elements; it drives the iterated sumset argument.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A nontrivial cycle of the shortcut map must satisfy the cycle
equation of
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]],
x_0 (2^n - 3^k) = rho_n = sum_{i=1}^k 3^{k-i} 2^{q_i}, so 2^n - 3^k must
divide rho_n; the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity/_index|auxiliary-modulus lead]]
writes this demand as Delta | Sigma(w) and shows that it constrains nothing
modulo any M coprime to Delta, so it is felt only at the primes of Delta. At
such a prime p the demand asks whether a sum of terms reaches the residue 0,
and Theorem 1 answers a question of that kind for 0-1 subset sums: for
eta < eta_0 and p > p_0(eta), every residue mod p, 0 included, is a nonempty
subset sum of more than eta^{1/10} p nonzero residues of which no residue
occurs eta p times. The
[[erdos_1964_addition_residue_classes_mod/_index|Erdős–Heilbronn (1964)]]
card holds the same kind of statement for any m distinct nonzero classes
once m >= 3(6p)^{1/2}. Neither transfers as it stands: rho_n is not a free
subset sum but has exactly k terms whose weights 3^{k-i} 2^{q_i} follow one
increasing position sequence, Theorem 1 needs a number of summands
proportional to p and so speaks only to primes of Delta below a fixed
multiple of the number of terms, and p_0(eta) is not given. The source is
context and a possible technique for mod-p reachability, not a consumed
result.
