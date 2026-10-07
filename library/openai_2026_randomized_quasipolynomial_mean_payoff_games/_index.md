---
name: openai_2026_randomized_quasipolynomial_mean_payoff_games
title: "OpenAI (2026): Randomized quasipolynomial-time mean-payoff games"
desc: |
  A randomized algorithm computing the zero-threshold winning set of a finite
  mean-payoff game with signed binary weights in 2^(O((log(L+2))^2)) bit
  operations on every random tape, correct with probability at least 7/8; a
  polynomial-time check certifies the winning regions and positional
  strategies or reports failure, giving an always-correct version with the
  same expected bound. Unrefereed release preprint, Lean-catalogued by the
  release, not audited here; claims checked, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:38:48Z
---

# OpenAI (2026): Randomized quasipolynomial-time mean-payoff games

[[_index|..]]

[[openai_2026_randomized_quasipolynomial_mean_payoff_games/openai_2026_randomized_quasipolynomial_mean_payoff_games.pdf|openai_2026_randomized_quasipolynomial_mean_payoff_games.pdf]]: ...

***

OpenAI, *Randomized quasipolynomial-time mean-payoff games*, OpenAI Math Release
preprint, September 25, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_randomized_quasipolynomial_mean_payoff_games.pdf](openai_2026_randomized_quasipolynomial_mean_payoff_games.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_randomized_quasipolynomial_mean_payoff_games/` sidecar. The
term was read in the release's root LICENSE file (Apache License 2.0) on
2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle were
copied on 2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026,
  author = {{OpenAI}},
  title = {{Randomized quasipolynomial-time mean-payoff games}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf}{OAI:Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1 and the game model of Section
1.1, Definition 2.2 (box comparisons), Proposition 2.5, Theorem 7.1 and
Corollary 8.1, read clause by clause in the canonical reading copy with labels
and pages checked against the PDF. The proof of Corollary 8.1 was read, not
verified. Theorem 6.3 and Corollary 6.4 are cited from their headings and were
not read clause by clause; Sections 3-6 were followed for the architecture
only. No proof is verified here, and no Lean was executed.

## Contents

The held copy has 41 letter-size pages, 583,649 bytes. The paper numbers its
results by section (Theorem 1.1, Corollary 8.1); the converter's canonical
reading copy beside the PDF numbers them consecutively (Theorem 1, Corollary
29). This card cites the PDF's labels and pages.

Setting and main theorem (Section 1.1, page 2). The game model is that of the
[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|deterministic companion's Theorem 1.1]]:
a finite directed graph in which every vertex has an outgoing edge, a Max/Min
partition of the vertices, signed integer weights in binary, self-loops and
parallel edges allowed, history-dependent strategies, and the lower limiting
average as payoff; L is the length of an explicit binary encoding. Theorem 1.1:
a uniform randomized algorithm returns the entire set of vertices from which
Max can force a nonnegative payoff, correctly with probability at least 7/8,
and on every random tape its cost is at most 2^(C (log_2(L+2))^2) bit
operations for an absolute constant C, preprocessing, recursion, intermediate
arithmetic and random-bit generation included. The probability concerns the
whole returned set, and the time bound holds even when the output is wrong.

Potential, certificate and always-correct version. After the weight transform,
the winning region is read off a unique integer potential in a box [0, B_*]
with B_* = 8nW: Proposition 2.5 (page 8) states that the vertices whose box
solution exceeds B_*/2 form the exact winning set, that a positional Max
strategy secures payoff at least 0 on it, and that a positional Min strategy
forces upper limiting average at most -1/n off it, both against
history-dependent opponents. The solver recovers that potential exactly with
probability at least 7/8 (Corollary 6.4, page 32, from the pointwise comparison
guarantees of Theorem 6.3, page 30), and Theorem 7.1 (page 32) gives the
uniform bit bound on every tape. Corollary 8.1 (page 37): a randomized
algorithm with the same per-trial bound returns either a failure symbol or the
exact winning set with an integer potential and positional strategies for both
players, the potential checked in polynomial time against the clipped
fixed-point equation; it never accepts an incorrect output and accepts with
probability at least 7/8, so repeating until acceptance gives an always-correct
procedure with expected quasipolynomial bit cost and no asserted bound on every
tape. An appendix gives a two-variable counterexample to a printed
variable-selection rule in one specific arXiv version of a claimed strongly
polynomial tropical algorithm, a comparison the paper confines to that version
and rule.

What the paper does not claim. No polynomial bound; no deterministic algorithm,
which is the companion's; nothing about one-player arenas, where the threshold
problem is a polynomial minimum-mean-cycle computation. The release's Lean
catalog (`lean/formalization.yaml` in the release) lists a declaration for
this paper's main result in its `OAI` namespace; the paper does not mention
it, nothing was built, replayed or audited here, and the listing adds no
reading or verification credit to this card. The release README warns that
unformalized results "could have issues".

## Bears on

**Bears on.** The same two spine-front doors as the deterministic companion,
as a qualifying note:
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|the shallow-hover door's plank-assembly game and progress-measure synthesis entries]]
and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|the DIV/CARRY door's energy-stratum synthesis]].
The certified form (Corollary 8.1) is the one the corpus's evidence discipline
could use if a two-player arena were ever built, since a returned potential is
a checkable certificate; as posed those arenas have one chooser, so nothing is
consumed and no lead is opened.
