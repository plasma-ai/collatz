---
name: openai_2026_mean_payoff_parity_games_quasipolynomial
title: "OpenAI (2026): Mean-payoff parity games in quasipolynomial time"
desc: |
  A uniform deterministic algorithm computing, in 2^(O((log(L+2))^2)) bit
  operations, every vertex from which Max can force both an even least
  priority seen infinitely often and nonnegative liminf mean payoff, with
  arbitrary signed binary rewards and unrestricted binary priorities, through
  quasipolynomially many queries to the deterministic mean-payoff companion.
  Unrefereed release preprint; claims checked, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:37:07Z
---

# OpenAI (2026): Mean-payoff parity games in quasipolynomial time

[[_index|..]]

[[openai_2026_mean_payoff_parity_games_quasipolynomial/openai_2026_mean_payoff_parity_games_quasipolynomial.pdf|openai_2026_mean_payoff_parity_games_quasipolynomial.pdf]]: ...

***

OpenAI, *Mean-payoff parity games in quasipolynomial time*, OpenAI Math Release
preprint, October 5, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026`; the
held PDF, `mean-payoff-parity.pdf` in the release, is retained as
[openai_2026_mean_payoff_parity_games_quasipolynomial.pdf](openai_2026_mean_payoff_parity_games_quasipolynomial.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_mean_payoff_parity_games_quasipolynomial/` sidecar. The term
was read in the release's root LICENSE file (Apache License 2.0) on 2026-10-06;
the PDF prints no license notice; the PDF and the TeX bundle were copied on
2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026,
  author = {{OpenAI}},
  title = {{Mean-payoff parity games in quasipolynomial time}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf}{OAI:Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1 and the objective of Section 1,
Proposition 2.1, Lemma 2.2, Theorem 3.2, Theorem 4.1 and Proposition 5.1, read
clause by clause on the PDF's page images, with their labels and pages. The
proofs of Proposition 2.1 and Lemma 2.2 were read, not verified; Sections 3-5
were followed for the architecture only. No proof is verified here, and no
Lean was executed.

## Contents

The held copy has 14 letter-size pages, 426,047 bytes. The paper numbers its
results by section (Theorem 1.1, Proposition 2.1); the converter's canonical
reading copy beside the PDF numbers them consecutively (Theorem 1, Proposition
2). This card cites the PDF's labels and pages.

Setting and main theorem (Section 1, page 1). An instance is a finite directed
graph in which every vertex has an outgoing edge, a Max/Min partition of the
vertices, an integer reward r(v) at each vertex and a priority p(v) in N at
each vertex, all in binary; the owner of the current vertex chooses the next
edge, and strategies are pure and may use the whole history. Max wins a play
when the least priority occurring infinitely often is even and the lower
limiting average of the rewards along the play is at least 0; Min's objective
is the complement. L is the length of a fixed explicit binary encoding.
Theorem 1.1: a uniform deterministic algorithm returns exactly the vertices
from which Max can force this conjunction against every Min strategy, in at
most 2^(C (log_2(L+2))^2) bit operations for an absolute constant C > 0; the
number of distinct priorities and the reward magnitudes are unrestricted.

Method. The ordinary mean-payoff solver enters only through Proposition 2.1
(page 3): the zero-threshold winning set of a finite nonempty total arena with
signed binary integer weights is computable deterministically in
2^(O((log_2(L_H+2))^2)) bit operations, with one positional Max strategy
winning on it and one positional Min strategy forcing strictly negative liminf
payoff off it, which the paper takes from the
[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|deterministic companion's Theorem 1.1]]
and its Corollary 7.1, converting vertex rewards to edge weights w(v, u) =
r(v). Lemma 2.2 (page 4) gives a uniform prefix bound -(N-1)W_H for one
positional Max strategy on a nonempty arena of size N on which Max wins
ordinary mean payoff from every vertex. Theorem 3.2 (page
7) proves determinacy of the conjunction, with a conjunction-winning Max
strategy of uniform prefix bounds; Theorem 4.1 (page 10) is a bounded-dominion
recursion in the reduced-precision style whose labels are correct on every
dominion of size at most the given bound for its player; Proposition 5.1 (page
11) counts 2^(O((log_2(n+2))^2)) mean-payoff queries, each of encoding length
polynomial in L+2, with the remaining work quasipolynomial in n and polynomial
in L.

What the paper does not claim. No polynomial bound, and no equivalence between
mean-payoff parity and energy parity games: it cites Chatterjee and Doyen for
relating the two and for membership of the threshold problem in NP intersect
coNP, and describes its own contribution as the full binary-length bound
obtained by combining its query bound with the companion theorem, the
recursive, strategy-combination and dominion ideas having predecessors it
names. The release's Lean catalog lists no formalization of this paper, and
the release README warns that unformalized results "could have issues".

## Bears on

**Bears on.**
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|the DIV/CARRY door's checked synthesis welding omega-regular divergence-language emptiness to an energy-decidable stratum]],
the one corpus entry that conjoins an omega-regular objective with an energy
condition. As posed that stratum has a single chooser, for which parity and
energy conditions were already decidable in polynomial time, so this is a
qualifying note: the preprint would matter only for a two-player formulation,
where it handles rewards of large binary length. No lead is opened and no
verdict changes.
