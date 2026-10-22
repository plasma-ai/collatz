---
name: keller_1999_finite_cycles_periodically_linear_permutations
title: "Keller (1999): Finite cycles of certain periodically linear permutations"
desc: |
  For the permutations g_p(pq + r) = (p + (−1)^r)q + r of Z with p > 1 odd,
  only finitely many cycles of each length (Theorem 1, page 155); g_3 is
  conjugate to Collatz's 1932 permutation, whose cycles of length at most 50
  are the four known (Corollary, by computer). The 1932-permutation problem
  page cites Theorem 1 directly. Publisher's PDF read; claims
  checked, proofs not verified; the print's limit γ_p for the cycle ratio
  should be γ_p/(1 + γ_p), which leaves Theorem 1 standing.
tags: []
sources: []
license: unstated
created: 2026-10-19T00:04:00Z
updated: 2026-10-19T07:38:05Z
---

# Keller (1999): Finite cycles of certain periodically linear permutations

[[_index|..]]

***

## Source and access

Timothy P. Keller, *Finite cycles of certain periodically linear
permutations*, Missouri Journal of Mathematical Sciences **11** (1999), no. 3,
152–157. DOI
[10.35834/1999/1103152](https://doi.org/10.35834/1999/1103152). The DOI comes
from the Crossref record; the print shows none, its running heads reading
"MISSOURI JOURNAL OF MATHEMATICAL SCIENCES" and "VOLUME 11, NUMBER 3, FALL
1999", and the author's address on page 157 is the Department of Mathematics,
George Mason University.

The file read is the publisher's PDF as Project Euclid serves it, fetched from
`https://projecteuclid.org/journals/missouri-journal-of-mathematical-sciences/volume-11/issue-3/Finite-Cycles-of-Certain-Periodically-Linear-Permutations/10.35834/1999/1103152.pdf`.
It has 6 PDF pages, the printed pages 152–157 typeset from TeX with a text
layer; it is not a scan, and it carries no cover sheet and no download stamp.

The pages print no copyright or license notice. The DOI's Crossref record
(`https://api.crossref.org/works/10.35834/1999/1103152`, read 2026-10-18)
carries no license field and names the publisher as the University of Central
Missouri, Department of Mathematics and Computer Science. The DOI resolves to
Project Euclid's article page, which refused automated reads on 2026-10-18, so
no publisher's statement of terms was observed. The term is `unstated`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 152–157 are file pages 1–6 (file page n is printed page
151 + n); every page number below is a printed page.

**Setting (pages 152–154).** The introduction defines the Collatz permutation
F of the positive integers by F(n) = 2n/3 for n ≡ 0, (4n − 1)/3 for n ≡ 1 and
(4n + 1)/3 for n ≡ 2 (mod 3), displays its inverse, extends it to Z by
F(0) = 0 and F(−n) = −F(n), and lists its known finite cycles (1), (2 3),
(4 5 7 9 6) and (44 59 79 105 70 93 62 83 111 74 99 66) (page 153). This F is
the corpus's α of Collatz's 1932 question: α(3n) = 2n, α(3n + 1) = 4n + 1,
α(3n + 2) = 4n + 3. Definition 1 (page 153): a periodically linear
permutation of Z is one with g(m) = a_r m + b_r for m ≡ r (mod p), a_r > 0 and
b_r rational, written g(pq + r) = t_r q + g(r) with a_r = t_r/p; Venturini's
theorem, quoted there, says such a g is a permutation of Z if and only if
g(i) and g(j) are incongruent modulo gcd(t_i, t_j) for distinct residues
i, j and the reciprocals 1/t_r sum to 1. Definition 2 (page 153): for an odd
p > 1, g_p(pq + r) = (p + (−1)^r)q + r with r ∈ {0, …, p − 1} is a
permutation of type V. Page 154 records that g_p fixes each r in
{0, …, p − 1}, contains the (p − 1)/2 transpositions (p, p + 1), …,
(2p − 3, 2p − 2), and has every cycle inside the positive or inside the
negative integers, so it treats N; E and O are the integers with even and
with odd residue r, and t counts the members of a cycle of length s that lie
in O.

**Results (pages 154–157).** Lemma A (page 154): for large n, g_p(n)/n is
close to (p + 1)/p on E and to (p − 1)/p on O. Lemma B (page 155) bounds t for
a cycle whose least member n_1 is large. Lemma C (page 155):
γ_p = log((p + 1)/p)/log(p/(p − 1)) is irrational for every integer p > 1.
Theorem 1 (page 155): for an odd integer p > 1 and every s ∈ N, g_p has only
finitely many cycles of length s. The proof (pages 155–156) argues by
contradiction: infinitely many cycles of length s would include ones with
arbitrarily large least member, since every member is below (2^s + 1) n_1,
and Lemma B would trap the integer t in an interval with no integer in it.
The same bounds reduce the search for cycles of length at most s to a finite
interval, and the Corollary (page 156), from a computer search at p = 3, says
the only finite cycles of the Collatz permutation of length at most 50 are the
four listed. Section 2 (pages 156–157) compares cycle lengths with the set
Λ(p) of convergent denominators, printing Λ(3) = {1, 2, 5, 12, 41, 53, 306,
…}, Λ(5) and Λ(7), notes that g_3 has no cycle of length 41 while g_5 has one
of length 7 (least member 9) and g_7 ones of lengths 11, 265 and 293 (least
members 25, 1621 and 3313), and conjectures (page 157) that for each p there
is N_p such that every cycle length s ≥ N_p of g_p lies in Λ(p); it adds that
there are reasonable grounds to doubt that g_p has only finitely many finite
cycles.

**Two slips in the print** (the corpus's own reading, author-recorded). First,
page 154 says that with f(n) = n − 1 the composite f ∘ g_3 is the Collatz
permutation. It is not (f(g_3(3)) = 3 while F(3) = 2); what holds is
F = f ∘ g_3 ∘ f^{-1}, that is F(n) = g_3(n + 1) − 1, so g_3 and F are
conjugate by the shift and the print's conclusion, that their cycle
structures are identical, stands; F's cycle through 44 is g_3's cycle through
the number 45. Second, the ratio t/s. For a cycle with large least member the
product of the multipliers, about ((p + 1)/p)^{s − t} ((p − 1)/p)^t, is
then 1, which forces t/s toward γ_p/(1 + γ_p), not toward γ_p as the printed
bounds of Lemma B (whose ends tend to s γ_p as δ → 0) and the proof of
Theorem 1 have it. The 12-cycle of g_3 has t = 5, close to
12 γ_3/(1 + γ_3) = 4.98 and far from 12 γ_3 = 8.51. The fractions 1/1, 1/2,
3/5 and 7/12, which Section 2 calls the first convergents of γ_3 and the
ratios t/s of the four cycles, are the ratios (s − t)/s and the convergents
of 1/(1 + γ_3) = log_2(3/2); the printed sets Λ(3), Λ(5) and Λ(7) are the
convergent denominators of γ_p/(1 + γ_p), not of γ_p, whose denominators for
p = 3 run 1, 3, 7, 24, …. These figures were recomputed here, and the cycles
of g_5 and g_7 that Section 2 names were traced. Since γ_p/(1 + γ_p) is
irrational exactly when γ_p is, the proof of Theorem 1 goes through with the
corrected interval, and the statement of Theorem 1 is unaffected. The
Corollary's search, whose bound comes from that interval, was not rechecked.
The Conjecture is recorded as printed; its Λ(p) is defined through γ_p, while
the values printed for it are those of the corrected ratio.

**Prospective consumers.**
[[../wiki/problems/collatz/collatz_1932_permutation/_index|The problem page
for Collatz's 1932 permutation]] records, citing Theorem 1 on page 155 and
noting that Kohl 2010 records it on its page 6, that α has at most finitely
many cycles of any given finite length.
That matches Theorem 1 at p = 3 through the conjugacy above: the cycles of α
on the positive integers are those of g_3 on the integers from 2 on, shifted
by one, and since α is odd its negative cycles are the negatives of its
positive ones, so the count holds on Z. The
[[../wiki/problems/collatz/_index|Collatz problem index]] repeats that Keller
bounds the cycles per length.
[[kohl_2010_residue_class_simple_group/_index|The Kohl (2010) card]]
records the same statement from Kohl's Section 5, citing this paper as Kohl's
reference [12], and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|L19's
ct_cycle_finiteness_fence lead]] carries it, citing Theorem 1 beside Kohl's
Section 5, as known context on α for Kourovka 21.74 (b). Each states it in a
form Theorem 1 supports through
the conjugacy; none consumes the Corollary, the Conjecture or the proof.

**Read status: claims checked.** The definition of F and the list of its
cycles (pages 152–153), Definitions 1–2 and Venturini's theorem as quoted
(page 153), the facts on g_p of page 154, Lemmas A–C and Theorem 1 (pages
154–155), the Corollary (page 156) and the Conjecture (page 157) were read
clause by clause on the page images of all six pages. The proof of Theorem 1
was read and is not verified; the two slips above were found in that reading
and checked by computation, and the Corollary's computer search was not
repeated. This card extracts no result page.
