---
name: erdos_1964_addition_residue_classes_mod
title: "Erdős–Heilbronn (1964): On the addition of residue classes mod p"
desc: |
  Shows every residue class mod p is a subset sum of any k distinct nonzero
  classes once k is at least 3(6p)^{1/2}, with an asymptotic count, and
  conjectures the zero-sum threshold 2p^{1/2} for every modulus. A possible
  technique for the residue fiber counts of cycle-equation sums (L349 in the
  cycle area G0); not consumed.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Erdős–Heilbronn (1964): On the addition of residue classes mod p

[[_index|..]]

[[erdos_1964_addition_residue_classes_mod/conjecture_3|conjecture_3]]: The Erdős–Heilbronn zero-sum conjecture with the constant 2, extended in
the text to composite moduli and finite abelian groups.

[[erdos_1964_addition_residue_classes_mod/erdos_1964_addition_residue_classes_mod.pdf|erdos_1964_addition_residue_classes_mod.pdf]]: ...

[[erdos_1964_addition_residue_classes_mod/theorem_i|theorem_i]]: Every residue class modulo a prime p is a subset sum of any k distinct
nonzero residues once k ≥ 3(6p)^{1/2}.

***

P. Erdős, H. Heilbronn: On the addition of residue classes mod $p$, Acta Arith.
9 (1964), 149--159 (MR 29 #3463; Zentralblatt 156, 48).

For a prime p and distinct non-zero residue classes a_1,...,a_k mod p, the
authors study F(N) = F(N; p; a_1,...,a_k), the number of solutions of e_1 a_1 +
... + e_k a_k = N (mod p) with each e_i in {0,1}. Theorem I proves F(N) > 0
whenever k >= 3(6p)^{1/2}, so every residue is representable as a subset sum
once k exceeds a constant times p^{1/2}; Theorem II proves the asymptotic F(N)
= 2^k p^{-1}(1+o(1)) provided k^3 p^{-2} tends to infinity with p. The sequence
1, -1, 2, -2, ..., a_k = (-1)^{k-1} [(k+1)/2] shows that Theorem I is almost
best possible, since F((p-1)/2) = 0 for k < 2(p^{1/2}-1), and that Theorem II is
best possible, since for p^{2/3} < k = O(p^{2/3}) the limit of p 2^{-k} F(0) as
p tends to infinity exceeds 1. The proof of Theorem I is elementary; that of
Theorem II uses finite Fourier series and diophantine approximation. This
paper is the origin of the Erdős-Heilbronn conjecture that a set of size >>
N^{1/2} in Z/NZ has a non-empty subset summing to zero, later proved for prime
N by Olson and in general by Szemerédi.

The retained folder-name PDF is the Rényi archive's eleven-page scan (Acta
Arith. 9 (1964), no. 2, 149--159, DOI 10.4064/aa-9-2-149-159; received 22
August 1963); printed p. n is PDF p. n - 148. The appendix "Unproved
Conjectures" (pp. 158--159) states Conjecture 1 (the constant 2 in Theorem
I), Conjecture 2 (the alternating sequence is extremal), Conjecture 3
($F(0)>0$ for $k>2p^{1/2}$, $p$ not necessarily prime, "may also be true for
finite abelian groups of composite order" (p. 159) and possibly for
non-abelian groups) and Conjecture 4 (which, the paper notes, follows from a
result of Scherk). Read status: claims checked for Theorems I and II with the
best-possible remark (p. 149) and for Conjectures 1--4 (pp. 158--159), read
on the page images; the proofs were not read. Result pages:
[[erdos_1964_addition_residue_classes_mod/theorem_i|theorem_i]]
and
[[erdos_1964_addition_residue_classes_mod/conjecture_3|conjecture_3]].
The scan's text layer carries no copyright or license line; the publisher's
record labels the PDF download "Pobierz zgodnie z CC-BY", which the English site
renders "Free download under CC-BY license", a Creative Commons Attribution
license with no version or URL named
(https://www.impan.pl/get/doi/10.4064/aa-9-2-149-159, read 2026-10-02); the site
footer "Copyright © 2026 by IMPAN. All rights reserved." speaks for the site,
not the article.

Source: <https://users.renyi.hu/~p_erdos/1964-18.pdf>.

**Results.**

- Theorem I (p. 149): F(N) > 0 if k >= 3(6p)^{1/2}: every residue class mod p
  is a subset sum of any k distinct non-zero classes once k reaches that bound
  (result page
  [[erdos_1964_addition_residue_classes_mod/theorem_i|theorem_i]]).
- Theorem II (p. 149): F(N) = 2^k p^{-1}(1+o(1)) provided k^3 p^{-2} tends to
  infinity as p tends to infinity.
- Extremal example (pp. 149, 158): The sequence 1,-1,2,-2,... shows Theorem I
  almost best possible (F((p-1)/2) = 0 if k < 2(p^{1/2}-1)) and Theorem II best
  possible (for p^{2/3} < k = O(p^{2/3}) the limit of p 2^{-k} F(0) exceeds 1).
- Conjecture 3 (p. 158): F(0) > 0 for k > 2p^{1/2}, p not necessarily prime,
  extended on p. 159 to finite abelian groups of composite order (result page
  [[erdos_1964_addition_residue_classes_mod/conjecture_3|conjecture_3]]).

## Bears on

**Bears on.** A possible technique, not a consumed result. In
[[../wiki/theory/g0_cycles/_index|the cycle area G0]] a cycle forces its carry
sum rho(w) to vanish modulo every divisor m of D(w) = 2^E - 3^{|w|}, and
[[../wiki/theory/g0_cycles/L349_ccet_order_leverage/_index|L349]] counts, for
odd squarefree m prime to 3 and r >= 3, the tuples (x_1, ..., x_{r-1}) with
3^{r-1} + sum_i 3^{r-1-i} 2^{x_i} in each residue class modulo m: its Theorem
J bounds the deviation of every such fiber count from its density by
additive characters, and J2 gives a criterion under which every residue class
modulo m is attained. Theorems I and II are the classical prototype of both
statements for subset sums: every residue class modulo a prime p is the sum
of a subset of any k >= 3(6p)^{1/2} distinct nonzero classes, and when
k^3 p^{-2} tends to infinity each class is hit by 2^k p^{-1}(1 + o(1))
subsets, the second proved by finite Fourier series and diophantine
approximation. The cycle sums are not subset sums of distinct residues: each
summand ranges over a coset of the powers of 2 and the modulus need not be
prime, so neither theorem applies as stated, and no claim or lead cites the
source.
