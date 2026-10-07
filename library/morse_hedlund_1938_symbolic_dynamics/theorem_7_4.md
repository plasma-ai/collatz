---
name: morse_hedlund_1938_symbolic_dynamics/theorem_7_4
title: "Theorem 7.4: non-periodic trajectories have P(n) ≥ n + μ − 1"
desc: |
  Theorem 7.4 (page 830): a non-periodic trajectory involving mu
  generating symbols has P(n) >= n + mu - 1 for its number P(n) of
  different n-blocks; with Lemma 7.1, Theorem 7.3 (P(m + 1) = P(m) for
  some m gives a period omega <= P(m)) and its corollary (pages 828-829).
  For two-sided trajectories; mu = 2 gives p(n) >= n + 1.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T19:38:08Z
---

# Theorem 7.4: non-periodic trajectories have P(n) ≥ n + μ − 1

[[morse_hedlund_1938_symbolic_dynamics/_index|Source digest]]

***

## Statement

Setting (§ 2, page 817; § 6, pages 824–825). A *trajectory* is the class of
shifts of a two-sided indexed sequence ⋯a_{−1}a_0a_1⋯ (2.1) over a
finite set of μ > 1 generating symbols; an *n-block* is a finite
subsequence a_{r+1}⋯a_{r+n} (2.3) up to shift. For a trajectory t,
P(n) = P_t(n) is the number of different n-blocks of t, its n-th
*permutation number*. A trajectory has the *period* r if an indexed
representation satisfies a_{n+r} = a_n for n = 0, ±1, ±2, ⋯ (§ 6,
page 824); *periodic* means having a period. The proof of Theorem 7.3
establishes this relation for its period ω as (7.4) on page 829.

Lemma 7.1 (page 828). If P(n) is the number of different n-blocks in a
trajectory t, P(n + 1) ≥ P(n).

**Theorem 7.3** (page 828). A trajectory t for which P(m + 1) = P(m)
for some m has a period ω ≤ P(m).

Corollary (page 829). For a non-periodic trajectory P(m + 1) > P(m)
for each m > 0. (The text adds that trajectories with
P(n + 1) = P(n) + 1 exist, so the relation is in a sense best
possible.)

Lemma 7.2 (page 829). If t is a trajectory which involves μ generating
symbols and has no period less than ω, then

    P(n) ≥ n + μ − 1                                              (7.5)

for all values n for which P(n) < ω.

**Theorem 7.4** (page 830). If t is a non-periodic trajectory involving
μ generating symbols,

    P(n) ≥ n + μ − 1.

Companions on page 830: Lemma 7.3, a recurrent trajectory with no
period less than ω has R(n) ≥ P(n) + n ≥ 2n + μ − 1 (7.6) for each n
with P(n) < ω (μ as in Lemma 7.2); Theorem 7.5, a non-periodic
recurrent trajectory involving μ generating symbols has
R(n) ≥ P(n) + n ≥ 2n + μ − 1 (7.8); Theorem 7.6, a trajectory involving
μ generating symbols with a minimum period ω has R(n) ≤ n + ω − 1
(7.9), n = 1, 2, ⋯, the first clause of a statement that continues on
page 831 with (7.10) and (7.11), not extracted here.

## Proof and use

**Read status: claims checked; proof read for its shape, not
verified.** Pages 817, 824 and 827–831 were read on the page images
of the held archive.org copy. The printed proof of Theorem 7.3
(page 829) argues that, with just P(m) dissimilar m-blocks, the symbol
following a copy of an m-block B_i is always the same ("Similarly the
elements immediately preceding copies of B_i must always be the
same"); a similarity relation [i + 1, i + m] ∼ [i + 1 + ω, i + m + ω]
with 0 < ω ≤ P(m) then propagates in both directions to a_{i+r} =
a_{i+r+ω} for all r (7.4). Lemma 7.2 is induction from n = 1, where
(7.5) is called clear, on Theorem 7.3's consequence P(m + 1) > P(m)
while P(m) < ω, and Theorem 7.4 is its unrestricted case. Nothing here
verifies these arguments.

Use. At μ = 2 the theorem is the corpus's Morse–Hedlund bound
p(n) ≥ n + 1 for an aperiodic word, consumed on
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/_index|mechanism_reach_ceiling]]
(the lower edge of its firing window, checked numerically on a Sturmian
word by its evidence scripts) and, as the contrapositive "complexity
< n + 1 at any n forces the stream eventually periodic", on
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor/_index|complexity_amplification_floor]];
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]
names it as classical contact. The 1940 sequel uses § 7 for
cell-chains in its Theorems 3.5–3.7, Lemma 7.2's bound for the periodic
series of Theorem 3.5 and this theorem's for the non-periodic ones
([[morse_hedlund_1940_sturmian_trajectories/theorem_3_7|Theorem 3.7 there]]).

Cautions. The print concerns two-sided trajectories and concludes with
a genuine period (Theorem 7.3) or non-periodicity (Theorem 7.4); the
proof uses both directions of the sequence. The consumers apply the
inequality to one-sided streams and read its failure as "eventually
periodic": that one-sided form (a one-sided word with P(n) ≤ n for
some n is eventually periodic, so a word that is not eventually
periodic has P(n) ≥ n + 1) is Theorem 1.3.13 of Lothaire's chapter 1
(held, unread, on its own card) and Coven–Hedlund's (not held), not a
statement of this paper. "Involving μ generating symbols" means that
μ symbols actually occur (the proof of Lemma 7.2 takes (7.5) at n = 1,
P(1) ≥ μ, as clear), so the binary bound n + 1 needs both letters to
occur.
