---
name: library/lopez_stoll_2009_sturmian_conjugacy
title: "López–Stoll (2009): the conjugacy map over a Sturmian word"
desc: |
  López–Stoll (2009): a 2-adic series (Theorem 1) and a generalized
  continued fraction (Corollary 2) for the conjugacy-map image of the
  intercept-0 mechanical words; examples suggest full digit complexity,
  with no theorem.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-09T15:13:08Z
updated: 2026-09-09T19:29:37Z
---

# López–Stoll (2009): the conjugacy map over a Sturmian word

[[library/_index|..]]

[[library/lopez_stoll_2009_sturmian_conjugacy/corollary_2|corollary_2]]: −1/Φ(1c_α) as a generalized continued fraction convergent in Z_2, with
B_0 = 3, B_1 = −1, A_1 = 2^{a_1}, A_{k+1} = 2^{q_{k+1} − q_{k−1}} and
B_{k+1} = 3^{(−1)^{k+1}} 3^{p_{k−1}} c_k, c_k the geometric quotient
(3^{p_k a_{k+1}} − 2^{q_k a_{k+1}})/(3^{p_k} − 2^{q_k}), as printed.

[[library/lopez_stoll_2009_sturmian_conjugacy/lopez_stoll_2009_sturmian_conjugacy.pdf|lopez_stoll_2009_sturmian_conjugacy.pdf]]: ...

[[library/lopez_stoll_2009_sturmian_conjugacy/theorem_1|theorem_1]]: For irrational α = [0; a_1, a_2, ...] with convergents p_k/q_k, the
conjugacy-map image of the upper mechanical word 1c_α is the 2-adically
convergent series −1/3 − Σ_{j≥0} (−1)^{j+1} 2^{q_{j+1}+q_j−1} /
(3 (3^{p_{j+1}} − 2^{q_{j+1}}) (3^{p_j} − 2^{q_j})), as printed.

***

## Source and access

Josefina López and Peter Stoll, *The 3x+1 conjugacy map over a Sturmian
word*, Integers **9** (2009), #A13, 141–162. Received 12/1/08, revised
2/25/09, accepted 3/5/09, as printed on page 141. Crossref lists the De
Gruyter DOI [10.1515/integ.2009.014](https://doi.org/10.1515/integ.2009.014)
for the article; no DOI is printed in the copy.

The inspected copy is the journal's own file
(`https://math.colgate.edu/~integers/j13/j13.pdf`, linked from the volume 9
contents page; 22 pages; running head "INTEGERS: 9 (2009)" with the journal
pagination 141–162; PDF dated 30 April 2009). Held as
[lopez_stoll_2009_sturmian_conjugacy.pdf](lopez_stoll_2009_sturmian_conjugacy.pdf):
610,903 bytes, SHA-256
`e6901bbe7b84af724575afd8d1b21674df3ced39c70f8c2aef6ac312d5dedf0b`. The copy
carries no printed usage notice. At the card's first filing no redistribution
grant had been verified; the journal's policy page, read on 2026-10-02,
states "An author's Work is licensed under a Creative Commons Attribution 4.0
International License" for every article
(https://math.colgate.edu/~integers/policies.html), and that journal-wide
grant decides the term. The same authors' later items — Integers 12 (2012)
#A28 and the unrefereed manuscript arXiv:2101.12747 (2021) — are different
sources and are not covered by this card.

## Digest and reading status

The paper works on the 2-adic integers Z_2 with T(x) = x/2 for even x and
T(x) = (3x + 1)/2 for odd x, the shortcut map of this corpus, and the
shift S(x) = x/2 (x even), (x − 1)/2 (x odd); the map convention is pinned
from the abstract and page 141. Φ is the unique homeomorphism of Z_2 with
Φ(0) = 0 and Φ ∘ S ∘ Φ^{-1} = T (display (1), page 141, credited to
[[library/bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias]]),
with Φ(2^{d_0} + 2^{d_1} + ···) = −Σ_i 2^{d_i}/3^{i+1} (display (2), page
142, credited to Bernstein) and Φ^{-1}(x) = Σ_k (T^k(x) mod 2) 2^k
(display (3)): Φ^{-1}(x) is the parity vector of x read as a 2-adic
integer, Φ(v) is the unique x with parity vector v, and the paper writes
one symbol for a word and for the 2-adic integer whose digits it lists. Φ
is a 2-adic isometry (display (4)) and Φ(x) ≡ x (mod 2) (display (5)).
Page 143 records that an eventually periodic parity vector has an
eventually periodic image, so Φ(Q_odd) ⊂ Q_odd, and that the
Bernstein–Lagarias periodicity conjecture Φ(Q_odd) = Q_odd would force
every aperiodic parity vector to an aperiodic image; the abstract states
as unknown whether any aperiodic v has an eventually periodic Φ(v).

The words treated are the mechanical words of irrational slope α and
intercept 0 (page 143): the characteristic word c_α with letters
⌊(j+1)α⌋ − ⌊jα⌋ = ⌈(j+1)α⌉ − ⌈jα⌉ for j = 1, 2, 3, ..., and its two
one-letter extensions 0c_α (letters ⌊(j+1)α⌋ − ⌊jα⌋, j ≥ 0) and 1c_α
(letters ⌈(j+1)α⌉ − ⌈jα⌉, j ≥ 0). With p_k/q_k the convergents of
α = [0; a_1, a_2, ...] (p_0 = 0, q_0 = 1, p_1 = 1, q_1 = a_1; page 144),
[[library/lopez_stoll_2009_sturmian_conjugacy/theorem_1|Theorem 1]]
(page 144) gives Φ(1c_α) as a 2-adically convergent series over the
convergents, from which Φ(c_α) = (3Φ(1c_α) + 1)/2 and
Φ(0c_α) = 3Φ(1c_α) + 1 by displays (1) and (5), and
[[library/lopez_stoll_2009_sturmian_conjugacy/corollary_2|Corollary 2]]
(page 145) rewrites −1/Φ(1c_α) as a generalized continued fraction
convergent in Z_2. Examples 4–9 (pages 146–149) print digit prefixes of
Φ(1c_α) for six slopes, α = 1/γ (γ the golden ratio; Example 7),
ln 3/27, π/6, 1/ln 3, ln 2/ln 3 and ln 2, with the number D(n) of digits
needed to exhibit all 2^n factors of length n for n ≤ 8 (table,
page 149); Example 3 (page 145) shares Example 7's slope 1/γ and prints
no digits, only the Fibonacci expansion
3 + 2^{F_1}/(−1 + 2^{F_2}/(3^{F_0+1} + ···)), convergent in Z_2 and
divergent by oscillation in R; Example 8 takes α = ln 2/ln 3 = log_3 2,
the slope of the canonical word of the corpus's g2 chapter. The
complexity claim is exactly this: "The examples suggest the full
complexity of the infinite words" (page 144) and "The given examples
suggest that Φ always maps Sturmian words to infinite words of full
complexity" (abstract) — an observation on the six words of Examples 4–9
(Example 3 prints no digits and shares Example 7's slope 1/γ), not a
theorem. Section 3 (pages 149–155) proves Theorem 1 and Corollary 2
through the set M_2 of 2-adic integers whose digits form a mechanical
word (Definition 10), the Halbeisen–Hungerbühler counting function ϕ
(Definition 13) and Lemmas 11–21; Section 4 (pages 155–161) shows that
the real-valued analog Φ_R(1c_α) is a devil's staircase and introduces
a dual map Φ* whose real expansion converges.

The corpus consumes the paper as prior art and as a printed handle, never
as a lemma. On the theory side,
[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699's prior-art section]]
and
[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|L696's standing section]]
name it as the nearest art to L696's word-to-seed face — examples
computed without a proof of the complexity they suggest, the
aperiodic-word-to-irrational-seed question left open — with
[[library/lagarias_2006_annotated_bibliography_2/_index|Lagarias's annotated bibliography II]],
entry 67, as the record that the question is open; that card lists this
paper as unread at primary, which this card now supplies. On the research
side,
[[research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|the family_seed_cantor_avoidance lead]]
cites Theorem 1 and Corollary 2 (pages 144–145) as the only printed
handle for exact 2-adic seeds of aperiodic words, its own
"López–Stoll-type" series for other word families being the lead's
extension, not the paper's;
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|phi_conjugacy_dictionary]]
records it as the nearest print reading the binary digits of Φ-images
(examples and an open question, no theorem);
[[research/spine_potential/g1_tower_kill_l527/leads/novelty_pass_mn_family/_index|novelty_pass_mn_family]]
lists it among its sources and names only the same authors' later items
in its body;
[[research/spine_potential/g1_tower_kill_l527/routes/sibling_v3_finite_flip_rigidity/_index|sibling_v3_finite_flip_rigidity]]
lists it among the nearest published neighbors of its fiber-counting
corollary, each off on a named axis; and
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]
cites it in its cite-and-distinguish list (empirical digit reading of
Φ-images, no law). The l528 routes
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|lopez_stoll_criticality_import]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|gap_b_parity_bit_event]]
name it only as the peer-reviewed machinery behind the 2021 manuscript
whose Theorem 1 they audit; they consume nothing from this paper.

**Read status: claims checked.** The map conventions and the definitions
of c_α, 0c_α and 1c_α (page 143), Theorem 1 (page 144) and Corollary 2
(page 145) were read clause by clause on the page images; the abstract's
open question and the complexity remarks (pages 141, 144, 146–149) in the
text layer. The proofs (Section 3), Section 4, and the printed digit
strings and D(n) values are not verified.

## Extracted results

- [[library/lopez_stoll_2009_sturmian_conjugacy/theorem_1|Theorem 1: the 2-adic series for Φ(1c_α)]].
- [[library/lopez_stoll_2009_sturmian_conjugacy/corollary_2|Corollary 2: the generalized continued fraction for −1/Φ(1c_α)]].
