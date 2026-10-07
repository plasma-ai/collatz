---
name: openai_2026_deterministic_quasipolynomial_mean_payoff_games
title: "OpenAI (2026): Deterministic quasipolynomial-time mean-payoff games"
desc: |
  A deterministic algorithm computing the zero-threshold winning set of a
  finite mean-payoff game with signed binary weights in 2^(O((log(L+2))^2))
  bit operations, L the explicit input length; exact rational values and
  globally optimal positional strategies, fixed and minimum energy credits,
  and tropical feasibility within the same bound. Unrefereed release
  preprint; claims checked, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T09:07:08Z
---

# OpenAI (2026): Deterministic quasipolynomial-time mean-payoff games

[[_index|..]]

[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/openai_2026_deterministic_quasipolynomial_mean_payoff_games.pdf|openai_2026_deterministic_quasipolynomial_mean_payoff_games.pdf]]: ...

[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|theorem_1_1]]: A uniform deterministic algorithm returns the exact zero-threshold winning
set of a finite mean-payoff game with signed binary weights in at most
2^(C (log_2(L+2))^2) bit operations, L the explicit input length. Claims
checked; proof not verified; unrefereed release preprint.

***

OpenAI, *Deterministic quasipolynomial-time mean-payoff games*, OpenAI Math
Release preprint, September 25, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_deterministic_quasipolynomial_mean_payoff_games.pdf](openai_2026_deterministic_quasipolynomial_mean_payoff_games.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_deterministic_quasipolynomial_mean_payoff_games/` sidecar. The
term was read in the release's root LICENSE file (Apache License 2.0) on
2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle were
copied on 2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026,
  author = {{OpenAI}},
  title = {{Deterministic quasipolynomial-time mean-payoff games}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf}{OAI:Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026}},
  year = {2026}
}
```

## Digest and reading status

The held copy has 27 letter-size pages, 512,482 bytes. The paper numbers its
results by section (Theorem 1.1, Corollary 7.1); the converter's canonical
reading copy beside the PDF numbers them consecutively (Theorem 1, Corollary
14). This card and its result page cite the PDF's labels and pages.

Setting (Section 1.1, page 2). A game is a finite directed graph on the
vertices 1, ..., n, every vertex with at least one outgoing edge, the vertices
split between Max and Min, and a weight w(e) in Z on each edge written in
binary; self-loops and parallel edges are allowed, the owner of the current
vertex chooses the next edge, and strategies may depend on the whole finite
history. The payoff of an infinite play is the lower limiting average of its
edge weights, and L is the length of a fixed explicit binary encoding of the
graph, ownership and weights.
[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|Theorem 1.1]]
(page 2): a uniform deterministic algorithm returns exactly the set of vertices
from which Max can force a nonnegative payoff against every Min strategy, in at
most 2^(C (log_2(L+2))^2) bit operations for an absolute constant C,
preprocessing, exact arithmetic, recursion and the output included. The paper
says a polynomial bound in the binary input would be a further improvement and
claims none.

Consequences (Sections 7-9). Corollary 7.1 (page 18) returns the exact value of
every vertex as a reduced rational and one positional strategy for each player,
optimal from every vertex at once against history-dependent opponents, in
2^(O((log_2(L+2))^2)) bit operations, the same quasipolynomial form, through
polynomially many threshold queries to Theorem 1.1; Corollary 7.2 (page 20)
transfers this to the
[[openai_2026_randomized_quasipolynomial_mean_payoff_games/_index|randomized companion]]
with success probability at least 7/8 for the whole output. Corollary 8.1 (page
21) treats one-resource energy games: given a start v and a nonnegative binary
credit c, it decides whether Max can keep every finite accumulated weight at
least -c from v, returning a positional Max policy on a positive answer, in
2^(O((log_2(L_c+2))^2)) bit operations with L_c the input length including the
start and credit, and it returns the exact minimum winning credit c_min(v), the
answer infinity included, with a policy winning at that credit, in
2^(O((log_2(L+2))^2)) bit operations; a finite minimum credit is at most (n-1)
times the largest absolute weight (shown in the proof, page 22), and the paper
cites Brim, Chaloupka, Doyen, Gentilini and Raskin for the characterization of
minimum credits by an energy progress measure. Corollary 9.1 (page 23) decides
tropical linear feasibility and tropical rank at least n-k for fixed k within
the same form of bound, the rank test's constant depending on k, through the
game reduction of Akian, Gaubert and Guterman.

Method (Sections 2-6, followed for the architecture only). The finite-box
comparison interface (Lemma 2.1, page 6) is imported from the companion, and
the game reduction at the recursion's initial box width (Proposition 2.2, page
6) is proved here; Theorem 2.4 (page 8) states that the labelling procedure of
Section 4 terminates and returns a sign for every vertex, + at every vertex
claimed by any Max witness and - at every vertex claimed by any Min witness,
the witnesses being the mass-bounded subsolutions and supersolutions of
Definition 2.3, and Sections 3-6 drive a recursion on box width and witness
mass whose call count gives the bit bound.

What the paper does not claim. No polynomial bound; nothing about one-player
arenas, whose value is a maximum or minimum cycle mean and whose threshold
problem classical minimum-mean-cycle algorithms already decide in polynomial
time; no result on mean-payoff parity games (the introduction cites the
pseudo-quasipolynomial algorithm of Daviaud, Jurdziński and Lazić for them as
earlier work), which the companion
[[openai_2026_mean_payoff_parity_games_quasipolynomial/_index|parity preprint]]
treats. The release's Lean catalog lists no formalization of this paper, and
the release README warns that unformalized results "could have issues".

**Read status: claims checked** for Theorem 1.1 and the game model of Section
1.1, Theorem 2.4, and Corollaries 7.1, 7.2, 8.1 and 9.1, read clause by clause
in the canonical reading copy with labels and pages checked against the PDF.
The proofs of Corollaries 7.1, 7.2, 8.1 and 9.1 were read, not verified.
Sections 3-6 were followed for the architecture only and no statement was
transcribed from them. No proof is verified here, and no Lean was executed.

**Bears on.** Two dormant ideation doors on the spine front frame approaches as
mean-payoff or energy games:
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|the shallow-hover door's plank-assembly game and its lex/ordinal progress-measure synthesis entry]],
which poses the shallow-horn adversary as a finite mean-payoff game and asks
for energy-game value iteration, and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|the DIV/CARRY door's checked synthesis of omega-regular emptiness with an energy-decidable stratum]].
Both arenas, as posed, have a single chooser, for which the threshold problem
was already polynomial, so the hook is a qualifying note rather than a
consumption: the preprint would matter for a two-player arena, for weights of
large binary length, or for certified positional strategies. No lead is opened
and no verdict changes.

## Extracted result

- [[openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|Theorem 1.1: deterministic quasipolynomial mean-payoff winning set]].
