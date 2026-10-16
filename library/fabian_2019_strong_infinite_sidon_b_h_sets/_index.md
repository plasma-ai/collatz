---
name: fabian_2019_strong_infinite_sidon_b_h_sets
title: "Fabian–Rué–Spiegel (2019): On strong infinite Sidon and B_h sets and random sets of integers"
desc: |
  α-strong B_h sets, whose h-fold sums with different largest summands differ
  by at least the α-th power of the largest summand, exist with
  counting exponent sqrt((h-1+α/2)^2+1-α) - (h-1+α/2) and have at most
  c n^((1-α)/h) elements up to n; B_h sets inside random sets. Context for the
  separated-sum window count of L526's theta-phase certificate lead.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Fabian–Rué–Spiegel (2019): On strong infinite Sidon and B_h sets and random sets of integers

[[_index|..]]

[[fabian_2019_strong_infinite_sidon_b_h_sets/question_5_1|question_5_1]]: Fabian, Rué and Spiegel's open question whether every α-strong B_h set S,
for 0 <= α < 1 and h >= 2, satisfies lim inf S(n)/n^((1-α)/h) = 0.

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_1|theorem_1_1]]: Fabian, Rué and Spiegel's theorem that for every 0 <= α < 1 there is an
α-strong Sidon set S with S(n) >= n^(sqrt((1+α/2)^2+1-α) - (1+α/2) + o(1)).

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_2|theorem_1_2]]: Fabian, Rué and Spiegel's theorem that for every 0 <= α < 1 and h >= 2
there is an α-strong B_h set S with
S(n) >= n^(sqrt((h-1+α/2)^2+1-α) - (h-1+α/2) + o(1)).

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_3|theorem_1_3]]: Fabian, Rué and Spiegel's theorem that for every 0 <= α < 1, h >= 2 and
α-strong B_h set S there is c = c(α,h) with S(n) <= c n^((1-α)/h); the
proof gives c = 4h^(1+1/h)/(2^((1-α)/h) - 1).

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_4|theorem_1_4]]: Fabian, Rué and Spiegel's theorem that for h >= 2 and 0 < δ <= 1 the random
set R_δ, which keeps each m with probability 1/m^(1-δ), contains with
probability 1 a B_h set S with
S(n) >= n^(sqrt((h-1+(1-δ)/2)^2+δ) - (h-1+(1-δ)/2) + o(1)).

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_2_1|theorem_2_1]]: Fabian, Rué and Spiegel's generalisation of their Theorem 1.2 to
(α, γ)-strong B_h sets for every h >= 2, 0 <= α < 1 and γ >= 1; the
exponent as printed differs from the one the proof chooses, and the page
records both.

[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_4_1|theorem_4_1]]: Fabian, Rué and Spiegel's transfer theorem that for 0 < δ <= 1 and h >= 2
a (1-δ, 2h2^(1+1/δ))-strong B_h set with S(n) >= n^(u(δ)+o(1)) yields, with
probability 1, a B_h set inside R_δ with the same counting exponent.

***

David Fabian, Juanjo Rué, Christoph Spiegel, On strong infinite Sidon and B_h
sets and random sets of integers. Journal of Combinatorial Theory, Series A 182
(2021), 105460. arXiv:1911.13275, doi:10.1016/j.jcta.2021.105460.

A set S ⊂ N is α-strong Sidon if |(x+w) - (y+z)| >= max{x^α,y^α,z^α,w^α} for
all x, y, z, w in S with max{x,w} ≠ max{y,z}, a quantitative strengthening of
the Sidon condition introduced by Kohayakawa, Lee, Moreira and Rödl. Theorem 1.1
constructs, for every 0 ≤ α < 1, an α-strong Sidon set with S(n) ≥
n^(√((1+α/2)²+1-α) - (1+α/2) + o(1)), improving both previous bounds whenever
α ≠ 0; Theorem 1.2 extends this to α-strong B_h sets with exponent
√((h-1+α/2)²+1-α) - (h-1+α/2), the first non-trivial such bound. Theorem 1.3
gives a complementary upper bound S(n) ≤ c n^((1-α)/h) for α-strong B_h sets,
whose exponent the lower bounds do not reach, and Theorem 1.4 transfers the
lower bounds to random sets: for h ≥ 2 and 0 < δ ≤ 1, in R_δ, where each m is
kept with probability m^(δ-1), there is with probability 1 a B_h set with S(n) ≥
n^(√((h-1+(1-δ)/2)²+δ) - (h-1+(1-δ)/2) + o(1)), a strong improvement on the
known lower bound for f(δ) when 5/6 < δ < 1 in the Sidon case. The method
adapts Cilleruelo's construction of an infinite Sidon set of density
n^(√2-1+o(1)), using his family of sets with his probabilistic deletion
argument, which applies for every h ≥ 2, rather than using Ruzsa's
probabilistic result as a black box. Supporting statements are a growth
estimate for Cilleruelo's family (Proposition 2.2), counting estimates
(Lemmas 2.6-2.7, Proposition 2.8), a finite upper bound that gives Theorem 1.3
(Proposition 3.1) and a transfer from strong B_h sets to random sets
(Theorem 4.1). Theorem 2.1, the generalisation to (α,γ)-strong B_h sets, is
printed with the exponent √((h-1+α)²+1) - (h-1+α), which differs from the
exponent its proof chooses for 0 < α < 1; the Theorem 2.1 page records both.
The paper's B_h sets require distinct h-fold sums only when the largest
summands differ, as printed on p. 3. Section 5 closes with Question 5.1,
whether every α-strong B_h set has lim inf S(n)/n^((1-α)/h) = 0.

Source: <https://arxiv.org/abs/1911.13275v2>. The copy read for this card is
arXiv:1911.13275v2 (6 December 2019), not the journal version; the labels and
pages cited here are that version's (pp. 1-15). The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1911.13275), every other right
reserved. Read status: claims checked for Theorems 1.1-1.4, 2.1 and 4.1 and
Question 5.1, each on its result page; no proof was checked.

**Results.** Labels and pages are those of arXiv:1911.13275v2.

- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_1|Theorem 1.1]]
  (p. 2): for every 0 ≤ α < 1 there is an α-strong Sidon set with
  S(n) ≥ n^(√((1+α/2)²+1-α) - (1+α/2) + o(1)), improving the two earlier
  bounds of Kohayakawa et al. whenever α ≠ 0.
- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_2|Theorem 1.2]]
  (p. 3): for every 0 ≤ α < 1 and h ≥ 2 there is an α-strong B_h set with
  S(n) ≥ n^(√((h-1+α/2)²+1-α) - (h-1+α/2) + o(1)).
- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_3|Theorem 1.3]]
  (p. 3): for every 0 ≤ α < 1, h ≥ 2 and α-strong B_h set S there is
  c = c(α,h) with S(n) ≤ c n^((1-α)/h); the proof gives
  c = 4h^(1+1/h)/(2^((1-α)/h) - 1).
- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_4|Theorem 1.4]]
  (p. 4): for h ≥ 2 and 0 < δ ≤ 1 the random set R_δ, keeping each m with
  probability 1/m^(1-δ), contains with probability 1 a B_h set with
  S(n) ≥ n^(√((h-1+(1-δ)/2)²+δ) - (h-1+(1-δ)/2) + o(1)).
- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_2_1|Theorem 2.1]]
  (p. 5): for every h ≥ 2, 0 ≤ α < 1 and γ ≥ 1 there is an (α,γ)-strong B_h
  set of polynomial density; the printed exponent and the one its proof
  chooses in (7) differ for α > 0, as the page records.
- [[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_4_1|Theorem 4.1]]
  (p. 11): for 0 < δ ≤ 1 and h ≥ 2, a (1-δ, 2h2^(1+1/δ))-strong B_h set with
  S(n) ≥ n^(u(δ)+o(1)) yields, with probability 1, a B_h set S* in R_δ with
  S*(n) ≥ n^(u(δ)+o(1)).
- [[fabian_2019_strong_infinite_sidon_b_h_sets/question_5_1|Question 5.1]]
  (p. 14): whether every α-strong B_h set, 0 ≤ α < 1 and h ≥ 2, has
  lim inf S(n)/n^((1-α)/h) = 0; open.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible counting pattern, not a consumed result.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index|The theta-phase certificate lead]]
on L526's corner-window door, a closed lead, certifies that the 57 alphabet
residues of its (7,5) exemplar are pairwise more than the window length W
apart modulo P, so that every window of W consecutive residues holds at most
one of them; fixing two summands of a 3-fold sum then confines the third to
one window, which bounds the 3-fold sums in any window by 1653, a step the
lead calls elementary pigeonhole of the Sidon/B_h[g] family. An α-strong B_h
set puts the separation on the h-fold sums themselves: two sums whose largest
summands differ are at least the α-th power of the largest summand apart.
Its finite form, Proposition 3.1 on the
[[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_3|Theorem 1.3]] page,
asks a fixed separation n^α between the sums of distinct h-sets inside [n]
and bounds such a set by 2h^(1+1/h) n^((1-α)/h) through the same pigeonhole,
intervals of length n^α around the sums inside an interval of length about
hn. What the paper could supply is that counting pattern and constructions of
dense sets with separated sums
([[fabian_2019_strong_infinite_sidon_b_h_sets/theorem_1_2|Theorem 1.2]]). It
works in the integers and separates the sums, where the lead works modulo P,
separates single residues and counts sums in a window; it proves nothing about
residues of powers of 2 and 3, and the lead itself records that its overlap
bound adds no logical content beyond its census-free emptiness proof. No claim
or lead cites the paper.
