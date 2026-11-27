---
name: wegner_2021_collatz_problem_generalized_3x_k
title: "Wegner (2021): The Collatz problem generalized to 3x+k"
desc: |
  Limit cycles of the 3x+k map for k prime to 6 up to 9997, from starts in
  [-2·10^7, 2·10^7], and the relation P_{k,n}(x) = P_{1,n}(k^{-1}x)
  between the mod 3^n distributions of Syracuse iterates, by which Tao's
  oscillation Osc_{m,n} is the same for every such k. The
  wegner_offset_transfer lead on L434 needs that relation at quantifier
  grade: it is an exact relabeling at distribution level, with no
  character-sum statement or rate of its own. PDF read; claims checked,
  proofs not verified.
tags: []
sources: []
license: CC-BY-NC-ND-4.0
created: 2026-10-19T00:01:06Z
updated: 2026-11-25T14:39:13Z
---

# Wegner (2021): The Collatz problem generalized to 3x+k

[[_index|..]]

***

## Source and access

Franz Wegner, *The Collatz Problem generalized to 3x + k*, preprint
arXiv:2101.08060v1 [math.DS], 20 January 2021 (the paper is dated
January 21, 2021); DOI
[10.48550/arXiv.2101.08060](https://doi.org/10.48550/arXiv.2101.08060).
One file of 291 pages holds the 13-page main paper and its 278-page
*Supplement: List of limit cycles for the Collatz problem 3x + k*. The
arXiv record lists v1 as the only version and gives no journal reference
(https://arxiv.org/abs/2101.08060, read 2026-10-18). The file read is
arXiv's PDF of v1, whose first page, and the supplement's first page,
are stamped `arXiv:2101.08060v1 [math.DS] 20 Jan 2021`, fetched from
https://arxiv.org/pdf/2101.08060v1. The PDF prints no license notice,
and no download stamp appears on its pages. The arXiv record for v1
names the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0
license (http://creativecommons.org/licenses/by-nc-nd/4.0/, read
2026-10-18); its NonCommercial and NoDerivatives elements make it a term
the holding policy does not count as open.

No file of this source is held: its CC BY-NC-ND 4.0 license is not an open
license under the library's holding policy, and the card cites the edition it
names above.

## Digest and reading status

File pages 1–13 carry the main paper's printed pages 1–13, and file
pages 14–291 carry the supplement's printed pages 1–278. Page numbers
below are the main paper's unless a supplement page is named. The
transcription covers the 13-page main paper only, not the supplement's
tables.

**The map and its limit cycles (pages 1–10).** The paper studies
Col_k(x) = 3x + k for odd x and x/2 for even x (display (6), page 2),
for integers x of both signs, and restricts to k and x_0 in D, the
integers congruent to ±1 mod 6 (pages 2–3): an even k sends every odd
iterate to infinity or a fixed point, a k divisible by 3 reduces to
k/3, and a common factor p of x and k gives Col_k(px') = p Col_{k'}(x')
(display (8)), which also yields negative k from positive k. The
Syracuse form (9) and its iterate (11) lead to the cycle equation
D x_i = F k with D = 2^a − 3^b (16), a the number of halvings and b the
number of odd steps, solved by (17); pages 4–5 reduce to cycles without
a shorter period and count ordered partitions (22)–(25). The summation
limits printed in (13) are garbled; its expanded second line,
3^{j−i−1} + 3^{j−i−2}2^{a_i} + ... + 2^{a[i,j−2]}, is the sum meant.
By the paper's account, every orbit computed for k <= 9997 in D, from x_0
in D with gcd(x_0, k) = 1 and |x_0| <= 2·10^7, ended in a limit cycle
(page 5).
Tables 1–3 (pages 6–8) list the cycles for k <= 149 with x_0, the cycle
element x_lc, a and b; the supplement lists them to k = 9997. Table 4
(page 9) gives the k with at least 100 cycles, k = 7153 having 2908
negative ones, and pages 8–10 work examples (k = 1, 139, 5, 13, 5137)
and a lattice of the admissible (a, b) (displays (27)–(28), Table 5).
The paper conjectures, as Lagarias did, that no orbit is unbounded for
odd k and that each k has finitely many cycles (page 2).

**Tao's distributions for 3x+k (pages 10–13).** Section 3 quotes Tao's
Theorem 1.3 from arXiv:1909.03562v2 (page 10). Display (29) defines
P_{k,n}(y) as the limit, as N → ∞, of the fraction of z in 1, ..., N
with Syr_k^n(2z + 1) ≡ y (mod 3^n); the print does not prove that the
limit exists. Display (33) is the recursion
P_{k,n+1}(y) = Σ 2^{−a} P_{k,n}((2^a y − k)/3), over the a >= 1 with
2^a y ≡ k (mod 3), derived from the heuristic that x_n comes from
x_{n+1} with probability 2^{−a} (displays (30)–(32)). Page 11
identifies P_{1,n} with the law of Tao's Syrac(Z/3^nZ) (display (34))
and (33) at k = 1 with
[[tao_2019_almost_all_orbits/lemma_1_12|Tao's Lemma 1.12]]; Tao's
finite sum over 1 <= a <= 2·3^n with its normalizing denominator equals
the infinite sum, since 2^a mod 3^{n+1} has period 2·3^n. Rewriting the
step as k^{−1}x_{n+1} = Syr_1(k^{−1}x_n) (display (35)) gives the
relation (37):

    P_{k,n}(x) = P_{1,n}(k^{−1}x),  equivalently  P_{k,n}(kx) = P_{1,n}(x),

with k^{−1} the inverse of k modulo 3^n. Table 6 (page 11) lists
P_{k,n} for n = 1, 2, 3 and k = 1, 5. Displays (38)–(46) (pages 11–12)
argue that the law of Syr_k^l mod 3^n is P_{k,n} for l >= n and
3^{l−n}P_{k,l} for l <= n. Page 13 takes
[[tao_2019_almost_all_orbits/proposition_1_14|Tao's oscillation
Osc_{m,n} of Proposition 1.14]] with c_Y = P_{k,n}(Y) (displays
(47)–(48)): Osc_{m,n} is the sum over Y in Z/3^nZ of
|P_{k,n}(Y) − 3^{m−n} P_{k,m}(Y)|, and since Y ↦ k^{−1}Y is a bijection
of Z/3^nZ, it does not depend on k in D. The argument also needs the
inverse mod 3^n to reduce to the inverse mod 3^m, which holds and which
the print leaves unsaid. The abstract draws the consequence that "this
piece of the proof" of Tao's Theorem 1.3 holds for every k in D, not
the theorem itself.

**Checks.** Relation (37) follows from (33) by induction on n, both
sides having initial value 1 at n = 0; an exact rational computation of
(33) for k = 5, 7, 11, 13 and −1 reproduces it at n = 3. The k = 1
entries of Table 6 equal Tao's Lemma 1.12 recursion computed exactly for
n = 1, 2, 3, and its k = 5 column is the k = 1 column relabeled by
x ↦ 5x, as (37) says. In display (49), Osc_{1,2} = 10/21 agrees with
Table 6, but the printed Osc_{1,3} = 2 and Osc_{2,3} = 2/3 do not:
(48) on Table 6 gives Osc_{1,3} = 19112/29127 (about 0.656) and
Osc_{2,3} = 622/1533 (about 0.406). The two wrong values play no part
in the k-independence argument.

**What the lead needs, at quantifier grade.** For every k in D, of
either sign, every n >= 1 and every x in Z/3^nZ, P_{k,n}(x) equals
P_{1,n}(k^{−1}x) exactly. Any bound on Osc_{m,n} at k = 1 therefore
holds for every k in D with the same constants, over the range of m and
n that Tao's statement has, uniformly in k. The relation is at
distribution level only. The print states no characteristic-function or
character-sum bound, no frequency set and no decay rate of its own: its
"decay property" (page 2) is Tao's bound on Osc_{m,n}, the quantity of
Proposition 1.14 (the label and title the print quotes from v2 match
Proposition 1.14 of the v7 the corpus reads), not the character decay of
[[tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17]];
[[tao_2019_almost_all_orbits/remark_1_18|Tao's Remark 1.18]] relates
the two. The print does not state the Fourier form at integer β = k,
that the transform of the 3x+k law at ξ equals the 3x+1 transform at
kξ. It follows from (37) by the substitution y = k^{−1}x, so a consumer
derives it rather than citing it.

Prospective consumers:
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/leads/wegner_offset_transfer/_index|L434's
wegner_offset_transfer lead, which states relation (37) and the
k-independence of the oscillation as printed and leaves the integer-beta
transfer to a derivation still to be filed on the door]],
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/leads/_index|L434's
leads index]],
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/_index|the
Tao consumption map for L434]] and
[[../wiki/research/g2_divergence/b2/_index|the b2 collection]], each of
which cites this card for the relation. All are prospective: no claim card
consumes a statement of this paper.

**Read status: claims checked** — the definitions and reductions of
pages 2–5 (displays (6)–(17)), display (29), the recursion (33), the
identification (34), the relation (35)–(37), Table 6, displays (46)–(49)
and the abstract's consequence, read clause by clause on the page
images, with (37), Table 6 and (49) checked by the computations above.
Unread at that grade: the counting formulas (22)–(25), the examples and
lattice of pages 8–10, and the cycle tables, which were looked at but
not checked entry by entry, the supplement included. No proof is
verified: the derivation (30)–(33) and the existence of the limit (29)
are not checked, and this card extracts no result page.
