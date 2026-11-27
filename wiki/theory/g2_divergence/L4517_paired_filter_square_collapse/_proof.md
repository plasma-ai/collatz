---
name: theory/g2_divergence/L4517_paired_filter_square_collapse/_proof
title: "Two successive opening filters leave only periodic tapes \u2014 proof"
desc: "The binary constraints for the opening filter and its square have three recurrent simple cycles and no positive ordinary paired realizer."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Two successive opening filters leave only periodic tapes — proof

***

This proves [[theory/g2_divergence/L4517_paired_filter_square_collapse/_index|L4517]] at author standing.


The constraint is determined by every consecutive block of seventeen
input bits. On such a block compute its nine length-nine $F$ outputs;
retain the block if these and their $F$ combination are binary. It is
therefore the path space of a directed graph with sixteen-bit states,
one edge per retained seventeen-bit block. This is an exact finite
reduction, independent of the existence of any integer realizer.

The shared evidence enumerates all $65536$ states and all $131072$
candidate edges. Exactly $230$ edges survive. The only recurrent
strongly connected components are

$$
\{0\},\quad\{65535\},\quad\{13107,26214,39321,52428\}.
$$

Each is a simple cycle, with the last spelling the shifts of $0011$.
After contracting those components, a separate topological sort removes
every vertex. Any infinite path in a finite directed graph eventually
remains in a recurrent strongly connected component, so the tape is
eventually one of the stated periodic tails.

Here is the elementary ordinary-integrality exclusion, without an
external premise. If an integer chain has a periodic tail beginning at
$J$, repeated use of the recurrence in $\mathbb Q_2$ gives

$$
v_J=\sum_{i\ge0}\frac{9-e_{J+i}}{243}(128/243)^i.
$$

The omitted term is $(128/243)^Nv_{J+N}$ and tends to zero 2-adically
because every $v_{J+N}$ is an ordinary integer. For a periodic digit
tail the series is the same rational geometric sum in the real and
2-adic fields. Its real value is in $[8/115,9/115]$, which contains
no integer. This contradicts integrality of $v_J$.

The graph does not classify a change of filter after the first image,
or an adaptive operation on a different domain. The opening filter's
quinary leading value $F(3125/128)$ is negative, so the positive
contraction argument is absent on that control. The periodic-tail
integrality argument itself excludes only the stated expanding paired
recurrence, not general signed or quinary cycles.
