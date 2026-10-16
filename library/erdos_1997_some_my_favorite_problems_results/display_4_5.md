---
name: erdos_1997_some_my_favorite_problems_results/display_4_5
title: "Display (4.5): T_n(H) < c n^{2−1/(r−1)} for bipartite H whose every induced subgraph has a vertex of degree below r"
desc: |
  Erdős's 1997 statement, attributed to Simonovits and himself, of the
  degenerate Turán conjecture with its parameter one more than the
  degeneracy, the remark that it is open even for r = 3, the companion
  lower-bound conjecture for graphs with an induced subgraph of minimum
  degree at least r, and the prize offers.
created: 2026-09-22T00:00:00Z
updated: 2026-10-08T01:29:58Z
---

***

## Statement

As printed on p. 64: "Let $H$ be a graph. The Turán number $T_n(H)$ of $H$
is the smallest integer $e_n$ for which every $G(n,e_n)$ contains $H$ as a
subgraph. Simonovits and I conjectured long ago that if $H$ is bipartite
and every induced subgraph of $H$ has a vertex of degree $<r$, then

$$
T_n(H)<cn^{2-1/(r-1)}\,. \tag{4.5}
$$

This conjecture is open even for $r=3$. We further conjecture that if $H$
has an induced subgraph, every vertex of which has degree $\ge r$, then

$$
T_n(H)>n^{2+\epsilon-1/(r-1)}
$$

I offer \$500 for a proof or disproof of each of our conjectures."

Filing observations, not review verdicts. The chapter's hypothesis "a
vertex of degree $<r$" in every induced subgraph says that $H$ is
$(r-1)$-degenerate; writing $r'=r-1$, (4.5) reads $T_n(H)<cn^{2-1/r'}$ for
bipartite $r'$-degenerate $H$, and "open even for $r=3$" is its case
$r'=2$, the case the 2026 counterexample refutes. The companion
conjecture's hypothesis, an induced subgraph every vertex of which has
degree $\ge r$, holds for every $H$ of minimum degree $r$. $T_n(H)$ here is
$\mathrm{ex}(n;H)+1$. The attribution "Simonovits and I conjectured long
ago" is Erdős's own.

**Source.** P. Erdős, *Some of My Favorite Problems and Results*, The
Mathematics of Paul Erdős I (1997), 47--67; printed p. 64 (PDF p. 79 of
the eBook), read on the page image. The copy read is identified
in the
[[erdos_1997_some_my_favorite_problems_results/_index|source digest]].

**Read depth.** Claims checked: the definition, (4.5), the companion conjecture
and the offer were read clause by clause on the page image. No proof or partial
result is printed. Nothing here is independently reviewed.

## Proof pointer

None printed. A partial result is Theorem 3.5 of N. Alon, M. Krivelevich
and B. Sudakov, *Turán numbers of bipartite graphs and related Ramsey-type
questions* (2003), and the disproof is
[[openai_2026_ten_advances_mathematics_theoretical_computer_science/chapter_10/theorem_1_2|Theorem 1.2]]
of Chapter 10 of the 2026 report.

## Dependencies

None stated.

## Bears on

None recorded.
