---
name: akiyama_frougny_sakarovitch_2008
title: "Akiyama–Frougny–Sakarovitch (2008): rational base number systems"
desc: |
  Akiyama–Frougny–Sakarovitch (2008): the p/q number system of the modified
  division algorithm. Every non-negative integer has a unique finite
  p/q-expansion (Theorem 1); L_{p/q} is neither regular nor context-free
  (Corollaries 7, 9 from Lemmas 6, 8); a length-k suffix fixes the residue
  mod p^k (Proposition 10); no infinite expansion but 0^ω is eventually
  periodic (Proposition 26). Odometer, digit-set conversion and the Mahler
  Z-number passage digested. Author copy of the Israel J. Math. print.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:37:38Z
updated: 2026-10-26T11:30:19Z
---

# Akiyama–Frougny–Sakarovitch (2008): rational base number systems

[[_index|..]]

[[akiyama_frougny_sakarovitch_2008/corollary_9|corollary_9]]: If q ≠ 1, the set L_{p/q} of p/q-expansions of the non-negative
integers is not a context-free language (Israel J. Math. 168 (2008), page
65); printed as a consequence of Lemma 8 and the classical pumping lemma.

[[akiyama_frougny_sakarovitch_2008/lemma_8|lemma_8]]: Let w be in L_{p/q} and w = uv a proper factorization. Then uv^k
belongs to L_{p/q} only if q^{(k−1)|v|} divides π(w) − π(u) (Israel J.
Math. 168 (2008), page 65) — the pumping obstruction behind Corollary 9
and Proposition 26.

[[akiyama_frougny_sakarovitch_2008/proposition_10|proposition_10]]: For every integer k and every word w in A^k there is a unique integer n,
0 ≤ n < p^k, such that w is the suffix of length k of the p/q-expansion of
all integers m congruent to n modulo p^k (Israel J. Math. 168 (2008), page
65).

[[akiyama_frougny_sakarovitch_2008/proposition_26|proposition_26]]: If q > 1, then no element of W_{p/q}, the set of infinite words labeling
paths from the root of the tree T_{p/q}, other than 0^ω is eventually
periodic (Israel J. Math. 168 (2008), page 75); by Definition 33, W_{p/q}
is the set of p/q-expansions of real numbers.

[[akiyama_frougny_sakarovitch_2008/theorem_1|theorem_1]]: Every non-negative integer N has a p/q-expansion, produced by the
modified division algorithm, which is an integer representation, and it
is the unique finite p/q-representation of N (Israel J. Math. 168 (2008),
pages 55 and 63).

***

## Source and access

Shigeki Akiyama, Christiane Frougny and Jacques Sakarovitch, *Powers of
rationals modulo 1 and rational base number systems*, Israel Journal of
Mathematics **168** (2008), 53–91, DOI
[10.1007/s11856-008-1056-4](https://doi.org/10.1007/s11856-008-1056-4).
The print's first page reads "ISRAEL JOURNAL OF MATHEMATICS 168 (2008),
53–91" over "DOI: 10.1007/s11856-008-1056-4", gives the affiliations Niigata
University; LIAFA, UMR 7089 CNRS and Université Paris 8; LTCI, UMR 5141,
CNRS / ENST, and carries the footnote "Work partially supported by the
CNRS/JSPS contract 13 569, and by the 'ACI Nouvelles Interfaces des
Mathématiques', contract 04 312. April 7, 2006 and in revised form January
7, 2007". The inspected copy is the file linked from Christiane
Frougny's publication list at IRIF
(`https://www.irif.fr/~cf/publications/IJM.pdf`). The copy read was
`akiyama_frougny_sakarovitch_2008.pdf`
(332,237 bytes). The publisher's article page shows "© Hebrew University Magnes
Press 2008" and names no license
(https://link.springer.com/article/10.1007/s11856-008-1056-4, read
2026-10-02). It has 39 pages carrying the journal's running heads and
printed page numbers 53–91 (PDF page n is printed page n + 52),
dvips/Ghostscript output with a reliable text layer. The publisher's file
was not inspected. The copy carries no printed usage notice on the pages
read.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Section 1 (pages 54–58) frames the distribution of {ξ (p/q)^n} modulo 1,
Mahler's Z-numbers [15] and the Josephus constant K(p) [17], and announces
Theorem 1 (page 55), Theorem 2 (page 55, in the form "every real in
[0, ω_{p/q}] has exactly one p/q-expansion, but for an infinite countable
subset of reals which have more than one such expansion"), the remark
that no p/q-expansion of a real is eventually periodic and in particular
none is finite (page 55), Theorem 3 (page 57: for p ≥ 2q − 1 there is a
subset Y_{p/q} of [0, 1) of Lebesgue measure q/p such that
Z_{p/q}(Y_{p/q}) is countably infinite) and Corollary 4 (page 57: the
positive z with {z (3/2)^n} ∈ [0, 1/3) ∪ [2/3, 1) for all n ≥ 0 form a
countably infinite set). Section 2 (pages 58–61) fixes words, the radix
and lexicographic orders, automata and transducers — letter-to-letter
transducers, sequential when the underlying input automaton is
deterministic, right transducers reading least significant digit first —
and representations in a system U = {u_i : i ∈ Z} with the evaluation map
π(d) = Σ d_i u_i.

Section 3 (pages 61–70), the integers. For coprime p > q ≥ 1 the modified
division (MD) algorithm writes N_0 = N and q N_i = p N_{i+1} + a_i with
a_i ∈ A = {0, …, p − 1} (display (1), page 62), stops when N_{k+1} = 0,
and yields N = Σ_{i=0}^{k} (a_i/q)(p/q)^i (2); the word a_k ⋯ a_0, written
most significant digit first, is a p/q-representation of N, unique by
Theorem 1 and therefore called the p/q-expansion ⟨N⟩_{p/q} (⟨0⟩ is the
empty word). The p/q number system is U = {(1/q)(p/q)^i : i ∈ Z} with the
alphabet A (page 63); for q = 1 it is base p, and the paper stresses that
it is not the β-expansion in base p/q. Lemma 5: π is injective on A^k, so
(3) π(u) = π(v) with |u| > |v| forces u = 0^h v.
[[akiyama_frougny_sakarovitch_2008/theorem_1|Theorem 1]] (page 63,
announced on page 55): every nonnegative integer N has a p/q-expansion
which is an integer representation, and it is the unique finite
p/q-representation of N. L_{p/q} is the set of expansions of the
nonnegative integers (Section 3.2, page 64), prefix-closed and, for q ≠ 1,
not suffix-closed; with the right contexts
RC_k(n) = {w ∈ A^{≤k} : ⟨n⟩_{p/q} w ∈ L_{p/q}}, Lemma 6 (page 64) shows
that a word of length k lies in RC_k(n) ∩ RC_k(m) iff n ≡ m (mod q^k), and
then RC_k(n) = RC_k(m), whence Corollary 7 (page 65): for q ≠ 1, L_{p/q}
is not regular.
[[akiyama_frougny_sakarovitch_2008/lemma_8|Lemma 8]] (page 65):
for w = uv ∈ L_{p/q} a proper factorization, uv^k ∈ L_{p/q} only if
q^{(k−1)|v|} divides π(w) − π(u);
[[akiyama_frougny_sakarovitch_2008/corollary_9|Corollary 9]]
(page 65): for q ≠ 1, L_{p/q} is not context-free (Lemma 8 with the
pumping lemma [12]);
[[akiyama_frougny_sakarovitch_2008/proposition_10|Proposition 10]]
(page 65): for every k and w ∈ A^k there is a unique n, 0 ≤ n < p^k, such
that w is the length-k suffix of the expansion of every integer
m ≡ n (mod p^k). Section 3.2.3 (pages 66–67) reformulates Proposition 10
as a "boosted Pascal machine" and states in prose, with Figure 3 for 3/2,
that a digit-to-digit right sequential transducer realizing the odometer
(the successor n ↦ n + 1 on expansions) "is easy to build"; no numbered
statement carries it. Section 3.2.4 (Proposition 11, Corollary 12): on
L_{p/q} the radix order agrees with the numerical order. Section 3.3
(pages 68–70): for a digit alphabet D ⊇ A the digit-set conversion
χ_D: D* → A* preserves π; Proposition 13 (page 69): χ_D is realizable by a
finite letter-to-letter sequential right transducer C_D (the transitions
are z --(d, a)--> z′ iff qz + d = pz′ + a (6), and only finitely many
states are accessible); integer addition is digit-wise addition followed
by χ_D for D = {0, …, 2(p − 1)} (Figure 4 (a) for 3/2); Remark 15: since
p/q is not a Pisot number for q ≠ 1, conversion to greedy representations
is not realized by a finite transducer.

Section 4 (pages 70–79), the tree T_{p/q}: Definition 16 — the partial
maps τ_a(n) = (pn + a)/q where this is an integer, d(n) the set of digits
a for which τ_a(n) is defined, nodes labeled by integers with root 0 and
an edge labeled a from n to τ_a(n) — with I_{p/q} the subtree whose path
labels avoid a leading 0 (Proposition 17: for q ≠ 1 no two subtrees of
I_{p/q} are isomorphic), the minimal and maximal words, the sequence G_k
(Definition 20), and W_{p/q}, the infinite words labeling infinite paths
from the root (Notation 25, page 74), whose finite prefixes are exactly
the words of 0*L_{p/q}.
[[akiyama_frougny_sakarovitch_2008/proposition_26|Proposition 26]]
(page 75): for q > 1 no element of W_{p/q} but 0^ω is eventually periodic,
a direct consequence of Lemma 8. Section 4.4 (pages 77–79), the Josephus
problem: Proposition 30, Corollary 31 and Remark 32 (page 77: for
p ≥ 2q − 1 the digits g_k of γ_{p/q} are related to the recurrence
G_{k+1} = ⌈(p/q) G_k⌉, the ⌈αx⌉ iteration of Odlyzko–Wilf [17]);
Example 3: ω_{3/2} is the constant K(3). Section 5 (pages 79–86), the
reals: Definition 33 (page 79) declares W_{p/q} the set of p/q-expansions
of reals, an element a expanding x = π(.a); Theorem 2 (page 80): every
real in [0, ω_{p/q}] has at least one p/q-expansion; Theorem 36: the reals
with more than one are countably infinite; Corollary 38: for p ≥ 2q − 1 no
real has more than two. Section 6 (pages 87–89): Lemma 46, Y_{p/q}
(Notation 47: q intervals of length 1/p; Y_{3/2} = [0, 1/3) ∪ [2/3, 1)),
Theorem 3 restated (page 88) as a consequence of Theorem 49 (for
p ≥ 2q − 1, a positive z lies in Z_{p/q}(Y_{p/q}) iff qz has two
p/q-expansions), Corollary 50, and the closing passage on Mahler's
Z-numbers (page 89): writing z (3/2)^n = h_n + r_n with r_n ∈ [0, 1/2),
the parity of h_n puts the fractional part of z (3/2)^n / 2 in
[0, 1/6) ∪ [2/3, 3/4) for all n (17), so a Z-number z has two
3/2-expansions by Theorem 49; Mahler's expansion of {z} for a given
h_0 = ⌊z⌋ is the minimal word w(h_0) of T_{3/2} starting at a node
labeled h_0, it must contain no factor 11, and the nonexistence of
Z-numbers is transferred to showing that no n has w(n) meeting those
constraints.

The corpus consumes the paper on research routes and attributes to it
on theory pages, without assigning the source an independent verification tier.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|L527's
afs_tape_dichotomy route]] names the paper its "printed base" for three
facts — unique finite expansions of integers (Theorem 1), L_{3/2} not
context-free (Corollary 9), no real's expansion eventually periodic
(Proposition 26, the printed exception 0^ω recorded beside it) — uses
Lemma 8 as its "pumping obstruction", reads Proposition 10 as base-3
residues read off the least-significant end, cites the odometer's
sequentiality and the addition-by-conversion mechanism of Section 3.3
behind its doubling machine, and calibrates against the Section 6 Mahler
passage; it places the ⌈3x/2⌉ integer-part recursion in "AFS §6", where
the print carries only the parity dichotomy for h_n, the recursion being
printed in Section 4.4 (Remark 32 and the Odlyzko–Wilf iterates), a
locator caution the route records.
[[../wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|L606's
derivation index]] attributes the doubling direction of its halving
package to the "addition/digit-set-conversion carry pattern" and records
that "AFS print the odometer's sequentiality" (Sections 3.3 and 3.2.3),
and its
[[../wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/derivation|derivation]]
says the same of the "carry mechanism" in its Attribution section;
[[../wiki/theory/models_computation/_index|the models_computation area]] names the
"rational-base-dynamics lane" as "base-3/2 numeration in the
Akiyama–Frougny–Sakarovitch style";
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton/_index|pisot_collar_skeleton]]
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/sibling_v3_finite_flip_rigidity/_index|sibling_v3_finite_flip_rigidity]]
name the paper as the ground of rational-base numeration and rigidity.
Mahler's paper is carded as
[[mahler_1968_powers_three_halves/_index|Mahler (1968)]];
Frougny–Klouda (RAIRO-TIA 46 (2012) 87–106), cited beside this paper on
the route, is a separate work not held. On the shelves the card sits with
the numeration automata of
[[dynamics_symbolic|the symbolic-dynamics shelf]].

**Read status: claims checked.** Theorem 1 (pages 55 and 63), Corollary
7, Lemma 8, Corollary 9 and Proposition 10 (page 65), the MD algorithm and
the definition of the p/q number system (pages 62–63), the odometer
subsection (pages 66–67), Notation 25 and Proposition 26 (pages 74–75) and
the introduction's form of Theorem 2 (page 55) were read on the page
images; Proposition 13 with the definition of χ_D, Definitions 16 and 33,
Theorem 2 (page 80), Theorem 3, Theorem 49 and the Section 6 Mahler
passage were read on the text layer; Lemmas 5 and 6 and every proof were
read only as far as needed to locate the statements. No proof is
verified; Sections 4.2, 4.3 and 5.2 and the results not named above
(Theorems 36 and 44, Propositions 35, 37, 42 and 45, Corollaries 38 and
50) were not read beyond their statements or headings.

## Paired-path applicability and print cautions

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/_index|paired-path dictionary]]
specializes the forward tree and bottom map to p=243, q=128. Its
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|source comparison]]
records the inspected Sections 3–4 statements, their exact scope and the
finite applicability checks. Nonperiodicity permits a sparse aperiodic
path; Corollary 31 and Theorem 3 require p>=255 at q=128, so p=243
does not qualify.
Page images 57, 65, 70–71, 75 and 77 were inspected for this application.
This is an author reading, not an independent audit.

Two printed formulas need mathematical care. In Lemma 27, page 75,
the displayed definition of rho_k omits the floor of the tail value.
Splitting the expansion into its integer prefix and tail shows that the
floor identity requires rho_k=floor(pi(.tail)); the unfloored tail is
not generally an integer. In Remark 32, page 77, the printed second
congruence omits q. The edge identity instead gives
g_(k+1)=qG_(k+1)-pG_k, hence g_(k+1)=qG_(k+1) mod p, with the digit
chosen in the bottom alphabet. The transcription preserves the printed
formulas; these corrected identities are derived from the definitions,
not attributed to those printed displays as written.

## Extracted results

- [[akiyama_frougny_sakarovitch_2008/theorem_1|Theorem 1: unique finite p/q-expansion of every non-negative integer]].
- [[akiyama_frougny_sakarovitch_2008/lemma_8|Lemma 8: the divisibility obstruction to pumping a suffix]].
- [[akiyama_frougny_sakarovitch_2008/corollary_9|Corollary 9: L_{p/q} is not context-free]].
- [[akiyama_frougny_sakarovitch_2008/proposition_10|Proposition 10: length-k suffixes are residues modulo p^k]].
- [[akiyama_frougny_sakarovitch_2008/proposition_26|Proposition 26: no expansion of a real but 0^ω is eventually periodic]].
