---
name: belaga_mignotte_1998_embedding_3x1_in_3xd
title: "Belaga–Mignotte (1998): Embedding the 3x+1 conjecture in a 3x+d context"
desc: |
  E. G. Belaga and M. Mignotte (1998), Experimental Math. 7:2, 145–151:
  the maps S_d(n) = odd(3n + d) on positive integers prime to 6, their
  fixed points, loops and cycles; Proposition 3.11 with Remark 3.13
  realizes every valuation word with distinct rotations and 2^{p_k} > 3^k
  as a k-cycle of S_d at d = 2^{p_k} − 3^k and at its multiples prime to
  6. L350's d_family_embedding_gate lead turns this into a falsifier gate
  for M92+ residue candidates. PDF read; claims checked, proofs not
  verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:06Z
updated: 2026-10-19T07:38:05Z
---

# Belaga–Mignotte (1998): Embedding the 3x+1 conjecture in a 3x+d context

[[_index|..]]

***

## Source and access

Edward G. Belaga and Maurice Mignotte, *Embedding the 3x + 1 Conjecture in a
3x + d Context*, Experimental Mathematics **7** (1998), no. 2, 145–151
(received May 28, 1996; accepted in revised form September 9, 1997). DOI
[10.1080/10586458.1998.10504364](https://doi.org/10.1080/10586458.1998.10504364)
(Project Euclid em/1048515662). The file read is the journal's typeset PDF as
Project Euclid serves it, fetched from
`https://projecteuclid.org/journals/experimental-mathematics/volume-7/issue-2/Embedding-the-3x1-conjecture-in-a-3xd-context/em/1048515662.pdf`:
7 PDF pages carrying printed pages 145–151, a vector file rather than a scan,
with printer's crop marks at the page corners and a text layer that drops the
"fi" ligatures and substitutes the mathematical symbols, so displays were read
on the page images. Its pages carry no download stamp. The foot of printed page
145 prints "© A K Peters, Ltd. 1058-6458/1998 $0.50 per page Experimental
Mathematics 7:2, page 145" (page 145). The Crossref record for the DOI (read
2026-10-18) carries no license field, and the article's page on Project Euclid
could not be read on 2026-10-18 (it answered with a bot-detection page). The
printed notice gives the term reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 145–151 are file pages 1–7 (printed page = file page + 144);
every page number below is a printed page. The paper replaces 3n + 1 by 3n + d
for odd d ≥ −1 prime to 3, studies the cycles of the resulting odd-to-odd maps,
and shows that every admissible valuation word is realized as a cycle of some
such map.

**The maps and the conjecture (pages 145–147).** With T(n) = n/2 for even n
and (3n + 1)/2 for odd n, the 3x+1 conjecture is split into (CD), no divergent
trajectories, and (CC), the only cycle is {1 → 2 → 1}, with the weaker finite
cycles conjecture (FCC) beside them (page 146). For odd d ≥ −1 not divisible by
3, S_d(n) = odd(3n + d), odd(m) being m stripped of its powers of 2; S_d(d) = d,
and page 146 lists cycles of lengths 2 and 7 for d = −1 and two of length 3 for
d = 5. The 3x+d Conjecture (page 146) posits, for each such d, a finite
termination set T_d that every orbit of an odd positive n prime to 3
eventually stays in, and splits into (CD_d) and (FCC_d). Section 2 (pages
146–147) restricts to D = (6N + 1) ∪ (6N + 5), the positive integers prime to
6, on which S(n) = odd(3n + 1) = odd(T(n)), and defines S_d: D → D for
d ∈ D ∪ {−1}.

**Fixed points, loops and cycles (pages 147–150).** Proposition 3.1 (page 147):
for d ∈ 6N ± 1, n is a fixed point of S_d exactly when n = d/(2^k − 3) for an
integer k > 1, so S_d has finitely many fixed points; n = d (k = 2) is the
trivial one, and there are no others when no 2^k − 3 other than 1 divides d.
Examples 3.2–3.3 (page 147) exhibit nontrivial fixed points (S_25, S_35, S_55,
S_65, S_325), and Example 3.4 states that S_d has at least m − 2 fixed points
when d is the product of the 2^l − 3 with 3 ≤ l ≤ m. A k-loop of S_d is an
orbit {n, S_d(n), ..., S_d^{k−1}(n)} with S_d^k(n) = n, a k-cycle when
moreover S_d^j(n) ≠ n for 0 < j < k. For
0 < p_1 < ... < p_k, π_k = (p_1, ..., p_k),
λ(π_k) = (p_2 − p_1, ..., p_k − p_1, p_k) and
A_k(π_k) = 3^{k−1} + 3^{k−2} 2^{p_1} + ... + 3·2^{p_{k−2}} + 2^{p_{k−1}}, which
depends only on p_1, ..., p_{k−1} (page 147). In the corpus's terms π_k is the
partial-sum sequence of the valuation word (p_1, p_2 − p_1, ..., p_k − p_{k−1}),
λ rotates the word by one place, 2^{p_k} − 3^k is the word's determinant and
A_k its cycle numerator ρ. Lemma 3.5 (page 148): A_k(π_k) ∈ D;
A_k(π_k) = A_k(π'_k) exactly when p_j = p'_j for j < k; and
3A_k(π_k) + 2^{p_k} − 3^k = A_k(λ(π_k)) 2^{p_1}. Proposition 3.6 (page 148):
for d ∈ 6N ± 1 and k ≥ 1, n ∈ D lies on a k-loop of S_d exactly when some π_k
satisfies n(2^{p_k} − 3^k) = d A_k(p_1, ..., p_{k−1}), display (3–1); its proof
(page 148) gives S_d^j(n) = d A_k(λ^j(π_k))/(2^{p_k} − 3^k), display (3–2)
(page 149). Proposition 3.7 (page 148): that loop is a k-cycle exactly when
π_k, λ(π_k), ..., λ^{k−1}(π_k) are distinct.

Proposition 3.11 (page 149): let k ≥ 1 and 0 < p_1 < ... < p_k with
2^{p_k} > 3^k and λ^i(π_k) distinct for 0 ≤ i < k; then there are d and n in D
such that n lies on a cycle of length k of S_d whose steps are
S_d^j(n) = (3S_d^{j−1}(n) + d) 2^{−p_j + p_{j−1}} for j = 1, ..., k, with
S_d^0(n) = n and p_0 = 0. The one-line proof takes d = 2^{p_k} − 3^k and
n = A_k(p_1, ..., p_{k−1}) in (3–2). Remark 3.13 (page 149) states, without
proof, that "the theorem" (Proposition 3.11) also holds with
d = Q(2^{p_k} − 3^k) and n = Q A_k(p_1, ..., p_{k−1}) for any Q ∈ D. Example
3.12 (page 149): d = 47 and (p_1, ..., p_4) = (1, 2, 3, 7) give the 4-cycle
65 → 121 → 205 → 331 → 65, called "the smallest cycle of length 4 given by
Theorem 2" (page 149); the label is a slip for Proposition 3.11, and the sense
of "smallest" is not stated. Theorem 3.14 (pages 149–150): for d ∈ D ∪ {−1}
and k ≥ 1, S_d has finitely many k-periodic points. The proof bounds a cycle's
least element by max{d − 4, 5d/7} for k = 2 and by 23d/5 for k = 3 (d > 0), and
in general by d k^C (3/2)^{k−1}, with C the effective constant of the
Baker–Wüstholz lower bound |1 − 3^k 2^{−l}| > k^{−C} (page 150).

**A periodically linear skeleton (pages 150–151).** Section 4 defines maps W_0
and W_1 on residue classes modulo 12, 24, 48 and 96, each a bijection from
its domain onto D, and their union W, a two-to-one map from D onto D with
S(n) = W_1(W_0^k(n)) for the k for which W_0^k(n) first enters the domain of
W_1; Remark 4.1 leaves the extension to S_d to the reader, and Remark 4.2
says W extends to the integers with minor technical adjustments.

**How the consumers use it.**
[[../wiki/research/g0_cycles/two_charge_census_l350/leads/d_family_embedding_gate/_index|L350's
d_family_embedding_gate lead]] reads the paper as the published half of the
corpus's d-family algebra: every admissible cyclic word (distinct rotations,
2^{p_k} > 3^k) is an integer 3x+d cycle at d its own determinant
2^{p_k} − 3^k, proved by Proposition 3.11 through the Proposition 3.6
criterion, and at its multiples by positive integers prime to 6, by Remark
3.13, which is stated without proof. That reading matches the print clause by
clause: the printed multiples are Q(2^{p_k} − 3^k) for Q ∈ D, positive
integers prime to 6 (an even or 3-divisible d leaves the domain D). The
realized cycle starts at
n = A_k = ρ, so by (3–1) the d = 1 member realizes the word exactly when
2^{p_k} − 3^k divides ρ, the corpus's D | ρ (the corpus's D is the
determinant, not the print's domain). The primitive member
d = (2^{p_k} − 3^k)/g with g = gcd(2^{p_k} − 3^k, ρ), the corpus's
D/gcd(D, ρ), is not printed; it follows from Proposition 3.6, whose
sufficiency proof treats any d in the domain satisfying (3–1), here at
n = ρ/g. A word whose rotations repeat still gives a k-loop by Proposition
3.6 but falls outside Proposition 3.11's exact-length conclusion; such a
word's length k and sum p_k share the repetition factor, so at a cell
(K, A) = (k, p_k) with gcd(K, A) = 1 every word meets the distinct-rotations
hypothesis.
The lead's upgrade step, holding the embedding statement against the print, is
met at claims-checked grade by this digest; its kill condition (admissibility
hypotheses that exclude the corner cell's words) reduces to the two
hypotheses above, 2^{p_k} > 3^k and distinct rotations. Proposition 3.11 and
Remark 3.13, with Q = 1, 5, 7 and 35, and the primitive member were also
checked by direct iteration on every word with k ≤ 5 and p_k ≤ 13 for this
reading (no evidence is retained), with no failure.

**Prospective consumers.**
[[../wiki/research/g0_cycles/two_charge_census_l350/leads/d_family_embedding_gate/_index|L350's
d_family_embedding_gate lead, the general-d falsifier gate over (M92)/(M92+)
residue candidates]];
[[../wiki/research/g0_cycles/w92_window_l229/leads/five_link_assembly/_index|L229's
five_link_assembly lead, whose link 5 is that gate]]; and the rows that repeat
the gate's summary in
[[../wiki/research/g0_cycles/two_charge_census_l350/leads/_index|L350's lead
folder]],
[[../wiki/research/g0_cycles/two_charge_census_l350/_index|L350's research
collection]],
[[../wiki/research/g0_cycles/w92_window_l229/leads/_index|L229's lead
folder]], [[../wiki/research/g0_cycles/_index|the g0_cycles research
area]] and [[../wiki/research/leads|the research leads catalog]]. All are
prospective: the gate is an open lead, and no claim consumes the paper.

**Read status: claims checked** — the definition of S_d and the 3x+d
Conjecture as posed (page 146); the domain D and S_d: D → D (page 147);
Proposition 3.1 (page 147); the definitions of loops, cycles, π_k, λ and A_k
(page 147); Lemma 3.5, Proposition 3.6 with (3–1) and Proposition 3.7 (page
148); display (3–2), Proposition 3.11, Example 3.12, Remark 3.13 and the
statement of Theorem 3.14 (page 149), all read clause by clause on the
page images. The proofs of Propositions 3.6, 3.7 and 3.11 were read and raise
no objection, but no check of them is filed, so no proof is recorded as
verified; the proof of Theorem 3.14, Examples 3.2–3.4 and Section 4 were read
for this digest and not checked. This card extracts no result page.
