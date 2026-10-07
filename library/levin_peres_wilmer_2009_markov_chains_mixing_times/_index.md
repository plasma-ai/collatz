---
name: levin_peres_wilmer_2009_markov_chains_mixing_times
title: "Levin–Peres–Wilmer (2009): Markov Chains and Mixing Times"
desc: |
  Levin, Peres, and Wilmer: finite Markov chains, coupling, and mixing; first-edition source.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T13:04:15Z
---

# Levin–Peres–Wilmer (2009): Markov Chains and Mixing Times

[[_index|..]]

[[levin_peres_wilmer_2009_markov_chains_mixing_times/theorem_5_2|theorem_5_2]]: Theorem 5.2: a coupling that remains together after meeting bounds total variation by its meeting-time tail.

***

## Source

David A. Levin, Yuval Peres, and Elizabeth L. Wilmer, *Markov Chains and
Mixing Times*, American Mathematical Society, 2009, xviii + 371 pp.
[AMS first-edition record](https://bookstore.ams.org/MBK/58) and
[author site with first-edition PDF and errata](https://pages.uoregon.edu/dlevin/MARKOV/).
The inspected electronic copy has 388 PDF pages, ends on printed p. 371,
and names all three authors on its title page; its theorem numbering matches
the first edition. It has no dated copyright/edition leaf, so its exact
revision date is not established. The author site calls the first edition
2008; the folder follows the AMS catalog's 2009 bibliographic year. Do not
substitute second-edition page or theorem numbers.

No PDF is bundled. Author-site access was located, but no grant to redistribute
this copy in a public repository was established.

## Read status

**claims checked**, restricted to [[levin_peres_wilmer_2009_markov_chains_mixing_times/theorem_5_2|Theorem 5.2]]
and its surrounding coupling definitions on printed p. 64 (PDF p. 81).
Title, contents, and the Chapter 5 opening were inspected. Other chapter
references below are reading routes, not checked results. No proof verification
or Collatz application is claimed.

## Digest

The book turns qualitative convergence of a finite Markov chain into quantitative
questions about how rapidly its distribution loses information about its starting
state. It organizes the work around transition kernels, stationary distributions,
total variation distance, coupling, bottlenecks, and spectral estimates. Its value
for Collatz research is primarily methodological: it gives precise questions to
ask of a proposed stochastic approximation instead of accepting apparent numerical
mixing as evidence that an arithmetic process is random.

A useful reading route starts with Chapter 1 for the finite-state conventions,
Chapter 4 for total variation and mixing time, and Chapter 5 for constructing
couplings. Chapter 7 supplies a complementary route through obstructions to fast
mixing; Chapters 12 and 13 develop eigenvalue and spectral-gap methods. These later
chapters are navigation targets rather than extracted theorems. The checked
Theorem 5.2 converts a coalescence-time tail bound for a valid coupling into a
bound between two time-t distributions. The real work in an application is to
construct that coupling and control its meeting time.

For a Collatz model that retains finitely many residue or carry states, this
suggests an explicit experiment: define a transition kernel, identify the law
that makes those transitions correct, and compare distributions from distinct
initial residue classes. A bottleneck or slow coupling could reveal persistent
arithmetic memory that a simple independent-parity model misses. Conversely, a
mixing estimate for that kernel controls only the specified random experiment.
It does not show that a fixed positive integer follows the kernel, that estimates
remain uniform as residue precision increases, or that every deterministic orbit
escapes an exceptional set. Those are separate mathematical bridges.
